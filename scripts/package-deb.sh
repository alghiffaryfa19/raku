#!/usr/bin/env bash
set -euo pipefail

# Package the compiled Raku binary into a Debian (.deb) archive.
#
# Usage:
#   scripts/package-deb.sh <binary_path> <version> <debian_version> <codename> [arch] [out_dir]
#
# Example:
#   scripts/package-deb.sh target/release/raku 0.1.0 13 trixie arm64 dist

if [[ $# -lt 4 ]]; then
    echo "Usage: $0 <binary_path> <version> <debian_version> <codename> [arch] [out_dir]" >&2
    exit 1
fi

BINARY_PATH="$1"
UPSTREAM_VERSION="$2"
DEBIAN_VERSION="$3"
CODENAME="$4"
ARCH="${5:-$(dpkg --print-architecture)}"
OUT_DIR="${6:-dist}"

if [[ ! -f "$BINARY_PATH" ]]; then
    echo "Error: binary not found at $BINARY_PATH" >&2
    exit 1
fi

# Strip leading 'v' if present; Debian package versions must start with a digit.
UPSTREAM_VERSION="${UPSTREAM_VERSION#v}"
if [[ ! "$UPSTREAM_VERSION" =~ ^[0-9] ]]; then
    echo "Error: invalid Debian upstream version '$UPSTREAM_VERSION' (must start with a digit)" >&2
    exit 1
fi

PKG_NAME="raku"
DEB_VERSION="${UPSTREAM_VERSION}-1~deb${DEBIAN_VERSION}"
OUT_FILE="${OUT_DIR}/${PKG_NAME}_${UPSTREAM_VERSION}_debian${DEBIAN_VERSION}-${CODENAME}_${ARCH}.deb"

WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT

STAGING="${WORKDIR}/pkg"
mkdir -p "${STAGING}/DEBIAN" "${STAGING}/usr/bin" "${OUT_DIR}"
chmod 0755 "${STAGING}" "${STAGING}/DEBIAN" "${STAGING}/usr" "${STAGING}/usr/bin"

# Install and strip binary
install -m 0755 "$BINARY_PATH" "${STAGING}/usr/bin/${PKG_NAME}"
if command -v strip >/dev/null 2>&1; then
    strip --strip-unneeded "${STAGING}/usr/bin/${PKG_NAME}" || true
fi

# Resolve shared library dependencies dynamically against the target Debian root
SHLIB_DIR="${WORKDIR}/shlib"
mkdir -p "${SHLIB_DIR}/debian"
cat > "${SHLIB_DIR}/debian/control" <<EOF
Source: ${PKG_NAME}

Package: ${PKG_NAME}
Architecture: ${ARCH}
EOF

SHLIB_OUT="$(cd "$SHLIB_DIR" && dpkg-shlibdeps -O "${STAGING}/usr/bin/${PKG_NAME}")"
DEPENDS="${SHLIB_OUT#shlibs:Depends=}"

INSTALLED_SIZE="$(du -sk "${STAGING}/usr" | awk '{print $1}')"

cat > "${STAGING}/DEBIAN/control" <<EOF
Package: ${PKG_NAME}
Version: ${DEB_VERSION}
Section: x11
Priority: optional
Architecture: ${ARCH}
Installed-Size: ${INSTALLED_SIZE}
Depends: ${DEPENDS}
Maintainer: Taoci GNU/Linux <dev@taoci.dev>
Homepage: https://github.com/alghiffaryfa19/raku
Description: Phone and tablet shell for Taoci GNU/Linux
 Raku is a Wayland phone and tablet shell built with GTK4 and
 gtk4-layer-shell for Taoci GNU/Linux (Debian ${DEBIAN_VERSION} ${CODENAME}).
EOF
chmod 0644 "${STAGING}/DEBIAN/control"

dpkg-deb --root-owner-group --build "${STAGING}" "${OUT_FILE}"

(
    cd "$OUT_DIR"
    sha256sum "$(basename "$OUT_FILE")" > "$(basename "$OUT_FILE").sha256"
)

echo "Built package: ${OUT_FILE}"
dpkg-deb --info "${OUT_FILE}"
dpkg-deb --contents "${OUT_FILE}"
