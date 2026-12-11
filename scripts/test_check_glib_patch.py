"""GLib 보안 검사기가 취약 버전과 잠금 파일의 출처 변경을 거부하는지 확인한다."""

import contextlib
import io
import unittest
from unittest.mock import patch

import check_glib_patch


class GlibPatchChecks(unittest.TestCase):
    # 현재 잠금 파일의 공식 GLib 릴리즈는 검사를 통과한다.
    def test_current_lock_passes(self):
        with contextlib.redirect_stdout(io.StringIO()):
            check_glib_patch.check()

    # 사본이 둘이면 전체 GTK 그래프의 안전한 단일 버전을 보장할 수 없다.
    def test_duplicate_glib_fails(self):
        packages = [
            {'name': 'glib', 'version': '0.22.11'},
            {'name': 'glib', 'version': '0.18.5'},
        ]
        with patch.object(check_glib_patch, 'cargo_packages', return_value=packages):
            with self.assertRaisesRegex(SystemExit, '하나만'):
                check_glib_patch.check()

    # 공식 수정 전에 배포된 버전은 사용할 수 없다.
    def test_unpatched_version_fails(self):
        packages = [{'name': 'glib', 'version': '0.19.9'}]
        with patch.object(check_glib_patch, 'cargo_packages', return_value=packages):
            with self.assertRaisesRegex(SystemExit, 'RUSTSEC-2024-0429'):
                check_glib_patch.check()

    # 버전 번호만 맞춘 로컬 또는 다른 출처의 대체 크레이트는 거부한다.
    def test_local_source_fails(self):
        packages = [{'name': 'glib', 'version': '0.22.11'}]
        with patch.object(check_glib_patch, 'cargo_packages', return_value=packages):
            with self.assertRaisesRegex(SystemExit, 'crates.io'):
                check_glib_patch.check()


if __name__ == '__main__':
    unittest.main()
