// Shows a one-line banner pointing to the other language's page,
// based on the browser's language. Never redirects.
// data-show-for="ja"     -> show when the browser prefers Japanese
// data-show-for="non-ja" -> show when it does not
(function () {
  var banner = document.querySelector(".lang-banner");
  if (!banner) return;

  var key = "langBannerDismissed:" + document.documentElement.lang;
  try {
    if (localStorage.getItem(key)) return;
  } catch (e) {}

  var langs = navigator.languages && navigator.languages.length
    ? navigator.languages
    : [navigator.language || ""];
  var prefersJa = Array.prototype.some.call(langs, function (l) {
    return /^ja(-|$)/i.test(l);
  });
  var showForJa = banner.getAttribute("data-show-for") === "ja";
  if (prefersJa !== showForJa) return;

  banner.hidden = false;
  banner.querySelector(".lang-banner-close").addEventListener("click", function () {
    banner.hidden = true;
    try {
      localStorage.setItem(key, "1");
    } catch (e) {}
  });
})();
