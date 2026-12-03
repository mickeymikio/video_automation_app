// g1-30tb-swap.js
// Shadowrocket http-response script (Nyarime method):
// rewrite the iOS SKU "g1.ios.20tb.m.v2" in one.google.com responses
// to the Google app 30TB App Store product "com.google.GoogleMobile.30tb.m".
// Only this one exact string is touched; everything else passes through unchanged.

var body = $response.body;

if (body && body.indexOf("g1.ios.20tb.m.v2") !== -1) {
  body = body.split("g1.ios.20tb.m.v2").join("com.google.GoogleMobile.30tb.m");
  $done({ body: body });
} else {
  $done({});
}
