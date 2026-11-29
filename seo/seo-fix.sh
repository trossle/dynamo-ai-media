#!/bin/bash
# SEO fixes for dynamoasi.com. Shows every change first and asks once before
# touching your site folder or the live site.
#   bash seo-fix.sh            -> prepare, ask, apply, deploy, check live
#   bash seo-fix.sh --rollback -> put back the last backup and redeploy
set -uo pipefail
RAW="https://raw.githubusercontent.com/trossle/dynamo-ai-media/main/seo"
WORK="/tmp/dynamo-seo-work"
BK="$HOME/Documents/site-backups"
say(){ printf "\n\033[1;36m%s\033[0m\n" "$*"; }

# ---- find the site folder
SITE_DIR=""
for d in "$HOME/Downloads/dynamo-site" "$HOME/Documents/dynamo-site" "$HOME/Desktop/dynamo-site"; do
  [ -f "$d/index.html" ] && grep -q "dynamoasi" "$d/index.html" && SITE_DIR="$d" && break
done
if [ -z "$SITE_DIR" ]; then
  SITE_DIR=$(grep -l "dynamoasi.com" $(find "$HOME/Downloads" "$HOME/Documents" "$HOME/Desktop" -maxdepth 4 -name index.html \
             -not -path "*/node_modules/*" -not -path "*site-backups*" 2>/dev/null) 2>/dev/null | xargs -I{} dirname {} | head -1)
fi
[ -z "$SITE_DIR" ] && { echo "Couldn't find the dynamoasi.com site folder. Tell Claude where it is."; exit 1; }
say "Site folder: $SITE_DIR"

deploy(){
  cd "$SITE_DIR" || return 1
  if [ -d .git ] && git remote | grep -q .; then
    git add -A . ':!*.env*' >/dev/null 2>&1
    git commit -qm "SEO: sitemap, robots, schema, breadcrumbs, 404 page, canonical tags" && echo "Committed."
    git push -q && echo "Pushed to $(git remote get-url origin)."
  fi
  if [ -d .vercel ] || ! { [ -d .git ] && git remote | grep -q .; }; then
    TOK=$(grep -hE '^(VERCEL_TOKEN|vercel_token)=' .env.local .env 2>/dev/null | head -1 | cut -d= -f2- | tr -d '"'"'")
    if [ -n "$TOK" ]; then npx --yes vercel --prod --yes --token "$TOK"
    else npx --yes vercel --prod --yes; fi
  fi
}

if [ "${1:-}" = "--rollback" ]; then
  LAST=$(ls -t "$BK"/dynamo-site-*.tgz 2>/dev/null | head -1)
  [ -z "$LAST" ] && { echo "No backup found in $BK"; exit 1; }
  read -r -p "Restore $LAST over $SITE_DIR and redeploy? (y/n) " a </dev/tty
  [ "$a" = "y" ] || exit 0
  ASIDE="$SITE_DIR.after-seo-$(date +%H%M%S)"
  mv "$SITE_DIR" "$ASIDE" && tar -xzf "$LAST" -C "$(dirname "$SITE_DIR")" || exit 1
  [ -d "$ASIDE/node_modules" ] && mv "$ASIDE/node_modules" "$SITE_DIR/"
  echo "Restored. The SEO version is kept at $ASIDE"
  deploy
  exit
fi

# ---- prepare changes on a copy
command -v python3 >/dev/null || { echo "python3 is missing. Run: xcode-select --install"; exit 1; }
curl -fsSL "$RAW/seo_fix.py" -o /tmp/seo_fix.py || { echo "Couldn't download the fixer."; exit 1; }
rm -rf "$WORK"; mkdir -p "$WORK"
rsync -a --exclude node_modules --exclude .git --exclude '.env*' --exclude .vercel "$SITE_DIR/" "$WORK/"
python3 -I /tmp/seo_fix.py "$SITE_DIR" "$WORK" || exit 1

say "Files that will change:"
CHANGED=$(cd "$WORK" && find . -type f ! -name .seo-report.json | while read -r f; do
  cmp -s "$WORK/$f" "$SITE_DIR/$f" 2>/dev/null || echo "${f#./}"; done)
echo "$CHANGED" | sed 's/^/  /'
[ -z "$CHANGED" ] && { echo "  nothing to change"; exit 0; }
echo
echo "Full diff: diff -ru \"$SITE_DIR\" \"$WORK\" | less"
read -r -p $'\nApply these to your site folder and put them live? (y/n) ' ans </dev/tty
[ "$ans" = "y" ] || { echo "Nothing changed. Your site is untouched."; exit 0; }

# ---- backup, apply, deploy
mkdir -p "$BK"; TS=$(date +%Y-%m-%d-%H%M)
tar -czf "$BK/dynamo-site-$TS-before-seo.tgz" -C "$(dirname "$SITE_DIR")" --exclude node_modules "$(basename "$SITE_DIR")"
say "Backup: $BK/dynamo-site-$TS-before-seo.tgz"
echo "$CHANGED" | while read -r f; do mkdir -p "$SITE_DIR/$(dirname "$f")"; cp "$WORK/$f" "$SITE_DIR/$f"; done
say "Deploying..."
deploy || { echo "Deploy failed. Your files are updated locally; undo with: bash seo-fix.sh --rollback"; exit 1; }

# ---- live checks
say "Waiting 40 s for the deploy to go live..."; sleep 40
B="https://www.dynamoasi.com"
for u in "$B/" "$B/robots.txt" "$B/sitemap.xml" "$B/privacy.html" "$B/terms.html" "$B/this-page-does-not-exist"; do
  printf "  %-48s %s\n" "$u" "$(curl -s -o /dev/null -w '%{http_code}  %{time_total}s' "$u")"
done
say "Redirect hops (should be 0 or 1):"
for u in http://dynamoasi.com https://dynamoasi.com http://www.dynamoasi.com; do
  printf "  %-28s %s\n" "$u" "$(curl -sIL -o /dev/null -w '%{num_redirects} hop(s) -> %{url_effective}' "$u")"
done
curl -sI "$B/" | grep -i "x-robots-tag" && echo "  ! a robots header is set on the home page"
curl -s "$B/" | grep -qi 'name="robots"[^>]*noindex' && echo "  ! home page has noindex" || echo "  no noindex on the home page"
curl -s "$B/" | grep -q '"FAQPage"' && echo "  FAQ schema is live"
say "Last step is yours: Google Search Console"
cat <<'EOT'
  1. Open search.google.com/search-console and add a "Domain" property: dynamoasi.com
  2. Copy the TXT record it shows -> GoDaddy -> dynamoasi.com -> DNS -> Add record -> TXT, Name @, paste
  3. Back in Search Console click Verify (can take up to an hour)
  4. Sitemaps -> enter sitemap.xml -> Submit
  5. URL inspection -> https://www.dynamoasi.com/ -> Request indexing
Undo everything: bash /tmp/seo-fix.sh --rollback
EOT
