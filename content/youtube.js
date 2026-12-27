// Bulle Block - YouTube video ads. Runs in the page's own world (MAIN) at
// document_start on YouTube and in its embedded players, before YouTube's
// scripts.
//
// The ads before and during a video come from the same servers as the video,
// so no network rule can tell them apart. But the player only knows to play
// them because the data describing the video lists them beside it. This takes
// those entries out before the player reads them, however the data arrives:
// written into the page, or fetched when the next video is opened.
//
// There is no switch in here: background.js registers this script only while
// "YouTube video ads" is on, and not on a paused site.

(() => {
  if (window.__bulleblock_youtube) return;
  window.__bulleblock_youtube = true;

  // Counts for the "Ad got through" report. content/picker.js asks with a
  // "bulleblock-yt-diagnose" event and reads the answer from the
  // data-bulleblock-yt-diag attribute on <html>. Nothing leaves the page.
  const stats = { page: 0, parse: 0, fetch: 0, xhr: 0, shorts: 0, retries: 0, skipped: 0 };
  document.addEventListener('bulleblock-yt-diagnose', () => {
    document.documentElement.setAttribute('data-bulleblock-yt-diag', JSON.stringify(stats));
  });

  // ── Taking the ads out ─────────────────────────────────────────────────

  const AD_KEYS = ['adPlacements', 'playerAds', 'adSlots'];

  const held = new Set(); // ids of videos YouTube will hold back (see "The wait")

  function stripPlayer(response) {
    if (!response || typeof response !== 'object') return false;
    let found = false;
    const id = response.videoDetails?.videoId;
    if (id) held[response.adSlots ? 'add' : 'delete'](id);
    for (const key of AD_KEYS) {
      if (key in response) {
        delete response[key];
        found = true;
      }
    }
    return found;
  }

  // Shorts arrive as a list of what to play next, with ads as entries of it.
  function stripShorts(list) {
    if (!Array.isArray(list?.entries)) return;
    const kept = list.entries.filter(e => !e?.command?.reelWatchEndpoint?.adClientParams?.isAd);
    if (kept.length === list.entries.length) return;
    stats.shorts += list.entries.length - kept.length;
    list.entries = kept;
  }

  // Every JSON the page reads comes through here, so look only in the places
  // a player response is known to sit, rather than walk the whole object.
  function strip(data, source) {
    if (!data || typeof data !== 'object') return data;
    try {
      let found = false;
      for (const part of Array.isArray(data) ? data : [data]) {
        if (!part || typeof part !== 'object') continue;
        found = stripPlayer(part) || found;
        found = stripPlayer(part.playerResponse) || found;
        found = stripPlayer(part.endpoint?.watchEndpoint?.unserializedPrefetchData?.playerResponse) || found;
        stripShorts(part);
        stripShorts(part.reelWatchSequenceResponse);
      }
      if (found) stats[source]++;
    } catch (err) {
      console.debug('[Bulle Block] Could not read video data.', err); // the page still gets it
    }
    return data;
  }

  // ── Where the data arrives ─────────────────────────────────────────────

  // The first video's data is a script in the page: var ytInitialPlayerResponse = {…}
  let initial = window.ytInitialPlayerResponse;
  strip(initial, 'page');
  Object.defineProperty(window, 'ytInitialPlayerResponse', {
    configurable: true,
    enumerable: true,
    get: () => initial,
    set: value => { initial = strip(value, 'page'); }
  });

  // A Proxy keeps the function's name, length and toString() as they were.
  JSON.parse = new Proxy(JSON.parse, {
    apply: (target, self, args) => strip(Reflect.apply(target, self, args), 'parse')
  });

  // response.json() and XHR's "json" type parse without calling JSON.parse.
  Response.prototype.json = new Proxy(Response.prototype.json, {
    apply: (target, self, args) => Reflect.apply(target, self, args).then(data => strip(data, 'fetch'))
  });

  const response = Object.getOwnPropertyDescriptor(XMLHttpRequest.prototype, 'response');
  Object.defineProperty(XMLHttpRequest.prototype, 'response', {
    ...response,
    get() {
      const data = response.get.call(this);
      return this.responseType === 'json' ? strip(data, 'xhr') : data;
    }
  });

  // ── The wait ───────────────────────────────────────────────────────────
  // When its answer had an ad to play first (adSlots), YouTube's server keeps
  // the video back for as long as the ad would have lasted, about 17 seconds
  // on the loading circle. Asking again usually brings an answer without one,
  // and then the video starts at once. So while a held video is loading, have
  // the player load it again. Measured 2026-12-27: 19 seconds to start
  // without this, 3 to 9 with it. Once a video has begun it is never
  // reloaded, or a slow connection would send it back to the start.
  const MAX_TRIES = 6;
  const UNSTARTED = -1;
  const PLAYING = 1;
  const BUFFERING = 3;
  let current = '';
  let start; // where the link or the watch history says to begin, in seconds
  let tries = 0;

  function askAgain() {
    const player = document.getElementById('movie_player');
    const response = player?.getPlayerResponse?.();
    const id = response?.videoDetails?.videoId;
    if (!id) return;
    if (id !== current) {
      current = id;
      start = response.playerConfig?.playbackStartConfig?.startSeconds; // only the first answer has it
      tries = 0;
    }
    const state = player.getPlayerState?.();
    if (state === PLAYING) tries = MAX_TRIES; // it has begun: leave it alone from here on
    if (!held.has(id)) return;
    // A reload with a start time waits as "unstarted", not "buffering". So does
    // a video the browser will not autoplay, but that one is paused.
    const loading = state === BUFFERING || (state === UNSTARTED && player.querySelector('video')?.paused === false);
    if (!loading || tries >= MAX_TRIES) return;
    tries++;
    stats.retries++;
    held.delete(id); // the next answer says whether it is still held
    player.loadVideoById(id, start);
  }
  setInterval(askAgain, 100);

  // ── Backstop ───────────────────────────────────────────────────────────
  // If an ad plays anyway, end it: press Skip if it is offered, otherwise
  // jump to the ad's end. The ad and the video share one <video>, so never
  // jump when what is loaded is about as long as the video itself. (About:
  // a 2 h 39 min video has been seen loaded 5 seconds short of its listing.)
  const SKIP = '.ytp-skip-ad-button, .ytp-ad-skip-button, .ytp-ad-skip-button-modern';
  let ended = ''; // the ad last jumped, so it is counted once

  function endAd() {
    const player = document.querySelector('.html5-video-player.ad-showing');
    const video = player?.querySelector('video');
    if (!video) return;
    player.querySelector(SKIP)?.click();
    const length = Number(player.getPlayerResponse?.()?.videoDetails?.lengthSeconds);
    if (!length || !Number.isFinite(video.duration) || Math.abs(video.duration - length) < 2 + length * 0.01) return;
    if (video.currentTime < video.duration - 0.2) video.currentTime = video.duration;
    if (ended !== video.src) {
      ended = video.src;
      stats.skipped++;
    }
  }
  setInterval(endAd, 250);
})();
