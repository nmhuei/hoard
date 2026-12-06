using System;
var cur = new Uri("http://127.0.0.1:5000/login?ReturnUrl=x&cap=CAP");
foreach (var loc in new[]{"/%2f%2fevil.oast.site/x", "/%5c%5cevil.oast.site/x", "/%252f%252fevil.oast.site/x", "/http://evil.oast.site/x", "//evil.oast.site/x", @"/\\evil.oast.site/x"}) {
  var cleaned = System.Text.RegularExpressions.Regex.Replace(loc, "(?i)%0[9ad]|[\\t\\r\\n]", "");
  if (cleaned.StartsWith("//", StringComparison.Ordinal)) cleaned = cur.Scheme + ":" + cleaned;
  if (Uri.TryCreate(cleaned, UriKind.Absolute, out var abs)) Console.WriteLine($"abs {loc} -> {abs} auth={abs.Authority}");
  else if (Uri.TryCreate(cur, cleaned, out var rel)) Console.WriteLine($"rel {loc} -> {rel} auth={rel.Authority}");
  else Console.WriteLine($"fail {loc}");
}
