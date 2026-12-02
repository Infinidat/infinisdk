The InfiniBox Object
====================

Getting System Name and Serial Number
-------------------------------------

The system name and serial numbers can be obtained directly from the :class:`infinisdk.infinibox.InfiniBox` object:

.. code-block:: python

		>>> system_name = system.get_name()
		>>> system_serial = system.get_serial()

Getting the System Model Name
-----------------------------

The :meth:`infinisdk.infinibox.InfiniBox.get_model_name` method retrieves the model information, as reported by the system:

.. code-block:: python

		>>> isinstance(system.get_model_name(), str)
		True

.. seealso:: :class:`infinisdk.infinibox.InfiniBox`

Opening and Closing SSH Ports
-----------------------------

You can open/close the SSH ports of the system as well as querying its status by:

.. code-block:: python

        >>> system.open_ssh_ports()  # doctest: +SKIP
        >>> system.close_ssh_ports()  # doctest: +SKIP
        >>> system.get_ssh_ports_status()  # doctest: +SKIP
		

Current User Operations
-----------------------------

The _CurrentUserProxy class allows you to perform operations related to the currently logged-in user, such as retrieving roles, listing owned pools, and changing the user's password.

You can access the current user proxy using:

.. code-block:: python

        >>> user = system.current_user  # doctest: +SKIP

Getting Owned Pools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Returns the list of pools administered by the current user:

.. code-block:: python

		>>> user.get_owned_pools()  # doctest: +SKIP

Getting User Roles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Returns the list of roles assigned to the current user:

.. code-block:: python

		>>> user.get_roles()  # doctest: +SKIP

Changing the User Password
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Changes the password of the currently logged-in user. Requires the current password and the new password.

.. code-block:: python

		>>> user.change_password("current_password", "new_password")  # doctest: +SKIP

.. note::

		This feature is only supported in system versions **8.6 or later**. 

		If called on an earlier version, a ``NotImplementedError`` will be raised.
		
		If you're using an older version, you can use:

		.. code-block:: python

    			>>> user.update_password("new_password")  # doctest: +SKIP
