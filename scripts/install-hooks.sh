#!/usr/bin/env bash
# Install the publish check as local git hooks in this clone (run once per clone).
# Hooks aren't versioned by git, so every new clone needs this.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
hooks="$(git rev-parse --git-path hooks)"
py="$(command -v python3 || command -v python)"

write_hook() {  # name, args
  printf '#!/usr/bin/env bash\nexec "%s" "%s/scripts/publish-check.py" %s\n' "$py" "$root" "$2" > "$hooks/$1"
  chmod +x "$hooks/$1"
  echo "installed $1"
}
write_hook pre-commit '--staged'
write_hook commit-msg '--msg "$1"'
write_hook pre-push   '--push'
