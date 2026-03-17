# generated from rosidl_generator_py/resource/_idl.py.em
# with input from moveo_moveit:msg/ArmJointState.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_ArmJointState(type):
    """Metaclass of message 'ArmJointState'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('moveo_moveit')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'moveo_moveit.msg.ArmJointState')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__arm_joint_state
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__arm_joint_state
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__arm_joint_state
            cls._TYPE_SUPPORT = module.type_support_msg__msg__arm_joint_state
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__arm_joint_state

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ArmJointState(metaclass=Metaclass_ArmJointState):
    """Message class 'ArmJointState'."""

    __slots__ = [
        '_position1',
        '_position2',
        '_position3',
        '_position4',
        '_position5',
        '_position6',
    ]

    _fields_and_field_types = {
        'position1': 'int16',
        'position2': 'int16',
        'position3': 'int16',
        'position4': 'int16',
        'position5': 'int16',
        'position6': 'int16',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('int16'),  # noqa: E501
        rosidl_parser.definition.BasicType('int16'),  # noqa: E501
        rosidl_parser.definition.BasicType('int16'),  # noqa: E501
        rosidl_parser.definition.BasicType('int16'),  # noqa: E501
        rosidl_parser.definition.BasicType('int16'),  # noqa: E501
        rosidl_parser.definition.BasicType('int16'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.position1 = kwargs.get('position1', int())
        self.position2 = kwargs.get('position2', int())
        self.position3 = kwargs.get('position3', int())
        self.position4 = kwargs.get('position4', int())
        self.position5 = kwargs.get('position5', int())
        self.position6 = kwargs.get('position6', int())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.position1 != other.position1:
            return False
        if self.position2 != other.position2:
            return False
        if self.position3 != other.position3:
            return False
        if self.position4 != other.position4:
            return False
        if self.position5 != other.position5:
            return False
        if self.position6 != other.position6:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def position1(self):
        """Message field 'position1'."""
        return self._position1

    @position1.setter
    def position1(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'position1' field must be of type 'int'"
            assert value >= -32768 and value < 32768, \
                "The 'position1' field must be an integer in [-32768, 32767]"
        self._position1 = value

    @builtins.property
    def position2(self):
        """Message field 'position2'."""
        return self._position2

    @position2.setter
    def position2(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'position2' field must be of type 'int'"
            assert value >= -32768 and value < 32768, \
                "The 'position2' field must be an integer in [-32768, 32767]"
        self._position2 = value

    @builtins.property
    def position3(self):
        """Message field 'position3'."""
        return self._position3

    @position3.setter
    def position3(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'position3' field must be of type 'int'"
            assert value >= -32768 and value < 32768, \
                "The 'position3' field must be an integer in [-32768, 32767]"
        self._position3 = value

    @builtins.property
    def position4(self):
        """Message field 'position4'."""
        return self._position4

    @position4.setter
    def position4(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'position4' field must be of type 'int'"
            assert value >= -32768 and value < 32768, \
                "The 'position4' field must be an integer in [-32768, 32767]"
        self._position4 = value

    @builtins.property
    def position5(self):
        """Message field 'position5'."""
        return self._position5

    @position5.setter
    def position5(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'position5' field must be of type 'int'"
            assert value >= -32768 and value < 32768, \
                "The 'position5' field must be an integer in [-32768, 32767]"
        self._position5 = value

    @builtins.property
    def position6(self):
        """Message field 'position6'."""
        return self._position6

    @position6.setter
    def position6(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'position6' field must be of type 'int'"
            assert value >= -32768 and value < 32768, \
                "The 'position6' field must be an integer in [-32768, 32767]"
        self._position6 = value
