from ..conftest import relevant_from_version


def test_cg_replica_including_snapshots(cg_replica):
    assert cg_replica.is_including_snapshots()


def test_cg_replica_snapshots_retention(cg_replica):
    assert cg_replica.get_snapshots_retention() == 55


def test_cg_replica_update_snapshots_retention(cg_replica):
    cg_replica.update_snapshots_retention(100)
    assert cg_replica.get_snapshots_retention() == 100


def test_cg_replica_lock_remote_snapshot_retention(cg_replica):
    assert cg_replica.get_lock_remote_snapshot_retention() == 50


@relevant_from_version('3.0')
def test_member_get_remote_entities(cg_replica):
    local_members = cg_replica.get_local_entity().get_members().to_list()
    remote_members = cg_replica.get_remote_entity().get_members().to_list()
    assert all(local_members)
    assert local_members
    assert all(remote_members)
    assert remote_members
    for local_member, remote_member in zip(local_members, remote_members):
        assert local_member.get_remote_entities() == [remote_member]
        assert local_member.get_remote_entity() == remote_member
        assert remote_member.get_remote_entities() == [local_member]
        assert remote_member.get_remote_entity() == local_member
