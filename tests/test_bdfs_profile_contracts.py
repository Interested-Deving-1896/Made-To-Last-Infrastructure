import copy
import unittest

from mtli.contracts.bdfs_profiles import (
    ProfileValidationError,
    normalize_filesystem_hierarchy_profile,
    normalize_linux_distribution_profile,
    normalize_linux_kernel_profile,
)


class BDFSProfileContractTests(unittest.TestCase):
    def test_filesystem_hierarchy_profile_normalizes_without_mutation(self):
        profile = {
            "schema_version": "1.0", "profile_id": "debian.rootfs.v1",
            "target": {"distribution": "debian", "release": "13", "architecture": "amd64",
                       "deployment": "desktop", "init_system": "systemd", "usr_merge": True},
            "path_policies": [{"path": "/etc", "owner": "distribution", "state": "mutable",
                               "mode": "0755", "symlink_policy": "within-root"}],
        }
        original = copy.deepcopy(profile)
        self.assertEqual(normalize_filesystem_hierarchy_profile(profile), profile)
        self.assertEqual(profile, original)

    def test_filesystem_hierarchy_rejects_traversal_and_duplicate_paths(self):
        base = {"schema_version": "1.0", "profile_id": "rootfs.profile",
                "target": {"distribution": "ubuntu", "release": "24.04", "architecture": "amd64",
                           "deployment": "server", "init_system": "systemd", "usr_merge": True},
                "path_policies": [{"path": "/etc/../root", "owner": "administrator", "state": "mutable"}]}
        with self.assertRaises(ProfileValidationError):
            normalize_filesystem_hierarchy_profile(base)
        base["path_policies"] = [{"path": "/etc", "owner": "administrator", "state": "mutable"},
                                 {"path": "/etc", "owner": "shared", "state": "mutable"}]
        with self.assertRaises(ProfileValidationError):
            normalize_filesystem_hierarchy_profile(base)

    def test_filesystem_hierarchy_rejects_non_string_enum_without_type_error(self):
        profile = {"schema_version": "1.0", "profile_id": "rootfs.profile",
                   "target": {"distribution": ["ubuntu"], "release": "24.04", "architecture": "amd64",
                              "deployment": "server", "init_system": "systemd", "usr_merge": True},
                   "path_policies": [{"path": "/etc", "owner": "administrator", "state": "mutable"}]}
        with self.assertRaises(ProfileValidationError):
            normalize_filesystem_hierarchy_profile(profile)

    def test_distribution_profile_accepts_declared_fields(self):
        profile = {"schema_version": "1.0", "profile_id": "ubuntu.24.04.amd64",
                   "distribution": "ubuntu", "release": "24.04", "architecture": "amd64",
                   "deployment": "desktop", "package_manager": "apt-dpkg",
                   "init_system": "systemd", "usr_merge": True, "rootfs_profile": "ubuntu.rootfs"}
        self.assertEqual(normalize_linux_distribution_profile(profile), profile)

    def test_distribution_profile_rejects_unknown_fields(self):
        profile = {"schema_version": "1.0", "profile_id": "ubuntu.24.04.amd64",
                   "distribution": "ubuntu", "release": "24.04", "architecture": "amd64",
                   "deployment": "desktop", "package_manager": "apt-dpkg",
                   "init_system": "systemd", "usr_merge": True, "rootfs_profile": "ubuntu.rootfs",
                   "execute_now": True}
        with self.assertRaises(ProfileValidationError):
            normalize_linux_distribution_profile(profile)

    def test_distribution_profile_rejects_unhashable_enum(self):
        profile = {"schema_version": "1.0", "profile_id": "ubuntu.24.04.amd64",
                   "distribution": {"value": "ubuntu"}, "release": "24.04", "architecture": "amd64",
                   "deployment": "desktop", "package_manager": "apt-dpkg",
                   "init_system": "systemd", "usr_merge": True, "rootfs_profile": "ubuntu.rootfs"}
        with self.assertRaises(ProfileValidationError):
            normalize_linux_distribution_profile(profile)

    def test_kernel_profile_accepts_build_and_artifact_contract(self):
        profile = {"schema_version": "1.0", "profile_id": "linux.kernel.v1",
                   "family": "upstream", "version": "6.12.1", "architecture": "amd64",
                   "source": {"root": "sources/linux", "revision": "abcdef0123456"},
                   "build": {"system": "kbuild", "output_root": "build/kernel", "out_of_tree": True,
                             "config_sha256": "a" * 64},
                   "artifacts": {"modules": "modules", "headers": "headers",
                                 "debug_symbols": "debug", "boot_artifacts": "boot"},
                   "delegation": {"build_engine": "LKF", "lifecycle_engine": "LKM"}}
        self.assertEqual(normalize_linux_kernel_profile(profile), profile)

    def test_kernel_profile_rejects_bad_digest_and_unknown_delegation(self):
        profile = {"schema_version": "1.0", "profile_id": "linux.kernel.v1",
                   "family": "upstream", "version": "6.12.1", "architecture": "amd64",
                   "source": {"root": "sources/linux", "revision": "abcdef0"},
                   "build": {"system": "kbuild", "output_root": "build/kernel", "out_of_tree": True,
                             "config_sha256": "not-a-digest"},
                   "artifacts": {"modules": "modules", "headers": "headers",
                                 "debug_symbols": "debug", "boot_artifacts": "boot"}}
        with self.assertRaises(ProfileValidationError):
            normalize_linux_kernel_profile(profile)


if __name__ == "__main__":
    unittest.main()
