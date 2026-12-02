import adeploy.main  # noqa: F401
from adeploy.common.deployment import Deployment


def test_clean_build_dir_preserves_other_namespace(tmp_path):
    prod = Deployment("app", "prod", "app", tmp_path)
    play = Deployment("app", "test", "play-app", tmp_path)
    prod_manifest = prod.manifests_dir / "service.yml"
    prod_manifest.parent.mkdir(parents=True)
    prod_manifest.touch()
    play.manifests_dir.mkdir(parents=True)
    secrets = tmp_path / "app" / "secrets"
    prod_secrets = secrets / "app" / "prod"
    play_secrets = secrets / "play-app" / "test"
    prod_secrets.mkdir(parents=True)
    play_secrets.mkdir(parents=True)

    play.clean_build_dir()

    assert prod_manifest.is_file()
    assert prod_secrets.is_dir()
    assert not play.manifests_dir.exists()
    assert not play_secrets.exists()
