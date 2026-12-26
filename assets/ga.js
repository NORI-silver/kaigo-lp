// アクセス解析。本番の kaigo.shiokonbu.com 以外（手元での確認など）では何もしない。入力した内容は送らない。
(function(){
  if (location.hostname !== "kaigo.shiokonbu.com") return;
  var ID = "G-ZYX17VBTWB"; // shiokonbu.com 総合（全サブドメイン共通。SEOツールは hostName で分けて読む）
  window.dataLayer = window.dataLayer || [];
  window.gtag = function(){ dataLayer.push(arguments); };
  // EU・英国・スイスなど、同意が要る地域ではクッキーを使わない
  gtag("consent", "default", {analytics_storage:"denied", ad_storage:"denied", ad_user_data:"denied", ad_personalization:"denied",
    region:["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"]});
  gtag("js", new Date());
  gtag("config", ID);
  gtag("config", "G-GTKFF5GDNK"); // kaigo.shiokonbu.com だけのプロパティ（2026-12-25 追加。総合と両方に送る）
  var s = document.createElement("script"); s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);
  // 道具が使われた回数だけを数える（選んだ中身は送らない）
  // 窓口へ進んだ回数も数える（2026-12-26 Nori「つないだ数はかなり重要」）。送るのは種類と、押したページだけ。どの窓口・どの番号・どのリンク先かは送らない。
  //   tel_click＝電話番号を押した／outbound_click＝市区町村などの外部のページへ進んだ
  document.addEventListener("click", function(e){
    var t = e.target.closest && e.target, b = t && t.closest("button[id]"), a = t && t.closest("a[href]");
    if (b && ["mk","cp","pr"].indexOf(b.id) >= 0) gtag("event", "tool_use", {tool: b.id, page_path: location.pathname});
    if (!a) return;
    var h = a.getAttribute("href") || "", ev = /^tel:/.test(h) ? "tel_click" : (/^https?:/.test(h) && a.hostname !== location.hostname) ? "outbound_click" : "";
    if (ev) gtag("event", ev, {page_path: location.pathname});
  });
})();
