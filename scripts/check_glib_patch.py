#!/usr/bin/env python3
"""GTK 의존성이 공식 수정이 포함된 GLib만 사용하는지 확인한다."""

import re

from dependency_notices import cargo_packages


# 잠금 파일에서 단일 crates.io GLib와 보안 수정 버전을 확인한다.
def check() -> None:
    packages = [package for package in cargo_packages() if package['name'] == 'glib']
    if len(packages) != 1:
        raise SystemExit('Cargo 잠금 파일에는 GLib 패키지가 하나만 있어야 합니다.')

    package = packages[0]
    version = re.fullmatch(r'(\d+)\.(\d+)\.(\d+)', package['version'])
    if version is None or tuple(map(int, version.groups())) < (0, 20, 0):
        raise SystemExit('RUSTSEC-2024-0429 수정이 포함된 GLib 0.20.0 이상이 필요합니다.')

    if package.get('source') != 'registry+https://github.com/rust-lang/crates.io-index' or not re.fullmatch(r'[0-9a-f]{64}', package.get('checksum', '')):
        raise SystemExit('GLib은 체크섬이 있는 crates.io 패키지여야 합니다.')

    print(f"GLib {package['version']}의 공식 보안 수정 버전과 잠금 파일 출처를 확인했습니다.")


if __name__ == '__main__':
    check()
