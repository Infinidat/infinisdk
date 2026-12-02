from urlobject import URLObject

from ..core import Field, SystemObject
from ..core.api.special_values import Autogenerate
from ..core.type_binder import TypeBinder


class UserBinder(TypeBinder):
    def get_password_policy(self):
        """Returns the system's password policy"""
        url = self.get_url_path().add_path("password_policy")
        return self.system.api.get(url).get_result()


class User(SystemObject):
    BINDER_CLASS = UserBinder

    FIELDS = [
        Field("id", type=int, is_identity=True, is_filterable=True, is_sortable=True),
        Field("type"),
        Field(
            "role",
            creation_parameter=True,
            mutable=True,
            is_filterable=True,
            is_sortable=True,
            optional=True,
        ),
        Field("roles", creation_parameter=True, type=list, mutable=True, optional=True),
        Field(
            "email",
            creation_parameter=True,
            mutable=True,
            default=Autogenerate("user_{uuid}@infinidat.com"),
        ),
        Field(
            "name",
            creation_parameter=True,
            mutable=True,
            is_filterable=True,
            is_sortable=True,
            default=Autogenerate("user_{uuid}"),
        ),
        Field(
            "password",
            creation_parameter=True,
            hidden=True,
            mutable=True,
            default="12345678",
        ),
        Field(
            "enabled",
            type=bool,
            mutable=True,
            feature_name="user_disabling",
            creation_parameter=True,
            optional=True,
        ),
        Field(
            "password_digest_version",
            type=int,
            is_filterable=True,
            is_sortable=True,
            feature_name="local_users_auth",
        ),
        Field("is_digest_sufficient", type=bool, feature_name="fips"),
        Field(
            "enforce_user_password_policy",
            type=bool,
            creation_parameter=True,
            optional=True,
            mutable=True,
            feature_name="password_policy",
            is_filterable=True,
            is_sortable=True,
        ),
    ]

    @classmethod
    def create(cls, system, **fields):
        if "role" not in fields and "roles" not in fields:
            fields["role"] = "PoolAdmin"  # For backwards compatibility
        return super(User, cls).create(system, **fields)

    def get_owned_pools(self):
        """Returns the pools that are owned by this user"""
        pools_url = "{}/pools".format(self.get_this_url_path())
        resp = self.system.api.get(pools_url)
        return [
            self.system.pools.get_by_id(pool_info["id"])
            for pool_info in resp.get_result()
        ]

    def _get_reset_password_path(self):
        return (
            URLObject(self.get_url_path(system=self.system))
            .add_path(self.get_name())
            .add_path("reset_password")
        )

    def reset_password(self, token):
        url = self._get_reset_password_path().add_path(token)
        self.system.api.get(url)

    def request_reset_password(self):
        self.system.api.post(self._get_reset_password_path())

    def is_builtin(self):
        return self.get_id() < 0

    def change_password(self, current_password: str, new_password: str):
        """
        Changes the current user's password by providing the current password and new password.

        This method allows users to change their own password through self-service.
        The backend API ensures users can only change their own password.

        :param current_password: The current password for the user
        :param new_password: The new password to set for the user
        :returns: API response result from the change_password endpoint
        :raises: NotImplementedError if the system version is earlier than 8.6
        """
        if self.system.get_version() < "8.6":
            raise NotImplementedError(
                "This feature is not supported in versions earlier than 8.6"
            )

        url = self.get_this_url_path().add_path("change_password")
        res = self.system.api.put(
            url,
            data={"current_password": current_password, "new_password": new_password},
        ).get_result()

        return res
