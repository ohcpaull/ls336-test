from typing import Annotated as A, Any

from ophyd_async.core import Command, SignalR, SignalRW, StandardReadableFormat as Format, TriggerableCommand

from numpy import ndarray

from secop_ophyd.SECoPDevices import ParameterType as ParamT, PropertyType as PropT, SECoPCommunicatorDevice, SECoPMoveableDevice, SECoPNodeDevice


class Lakeshoreio(SECoPCommunicatorDevice):
    """communicator for T"""

    # Module Properties
    description: A[SignalR[str], PropT()]
    implementation: A[SignalR[str], PropT()]
    interface_classes: A[SignalR[ndarray], PropT()]
    features: A[SignalR[ndarray], PropT()]

    # Module Parameters
    pollinterval: A[SignalRW[float], ParamT()]  # reconnect interval
    timeout: A[SignalR[float], ParamT()]  # timeout
    wait_before: A[SignalR[float], ParamT()]  # wait time before sending
    is_connected: A[SignalRW[bool], ParamT()]  # connection state

    # SECoP Commands
    communicate: Command[[str], str]
    """send a command and receive a reply
    
    using end_of_line, encoding and self._lock
    for commands without reply, the command must be joined with a query command,
    wait_before is respected for end_of_lines within a command.

    Call as: communicate.execute(arg: str, wait_for_idle: bool = False) -> str
    """
    reconnect: TriggerableCommand
    """close and open connection
    
    sometimes a reconnect helps to heal a broken connection
    """
    writeline: Command[[str], None]
    """send a command without needing a reply
    
    For keeping a request-reply scheme it is recommended to overwrite
    this method to append a query on the same line, for example:
    
    .. code::
    
        def writeline(self, command):
            self.communicate(command + ';*OPC?')
    
    or to add an additional query which is returning always a reply, e.g.:
    
    .. code::
    
        def writeline(self, command):
            with self._lock:  # important!
                self.communicate(command, noreply=True)
                self.communicate('*OPC?')
    
    The first version is preferred when the hardware allows to join several
    commands by a separator.

    Call as: writeline.execute(arg: str, wait_for_idle: bool = False) -> None
    """
    multicomm: Command[[list[Any]], list[Any]]
    """communicate multiple request/replies in one go
    
    :param requests: a sequence of tuple of (command, request_expected, delay)
        if called internally, a sequence of strings (command) is also accepted
    :return: list of replies
    
    This method may be rarely used, it is intended when the hardware needs
    that several commands are not intercepted by an other client or by the poller,
    for example selecting a channel before reading it. Or when wait times different
    from 'wait_before' have to be specified.
    
    These cases may also handled by adding an additional method to the IO class.
    This could also be a custom SECoP command.
    Or, in the case where all useful commands in this IO class need it,
    :meth:`communicate` may be overridden.
    
    This method should be used in the following cases:
    
    1) you want to use a generic communicator covering above use cases over SECoP.
    2) you do not want to subclass the IO class.

    Call as: multicomm.execute(arg: list[Any], wait_for_idle: bool = False) -> list[Any]
    """


class Temperatureloop(SECoPMoveableDevice):
    """Sample Temperature"""

    # Module Properties
    description: A[SignalR[str], PropT()]
    implementation: A[SignalR[str], PropT()]
    interface_classes: A[SignalR[ndarray], PropT()]
    features: A[SignalR[ndarray], PropT()]

    # Module Parameters
    value: A[SignalR[float], ParamT(), Format.HINTED_SIGNAL]  # current value of the module; Unit: (K)
    status: A[SignalR[ndarray], ParamT()]  # current status of the module
    target: A[SignalRW[float], ParamT(), Format.HINTED_SIGNAL]  # target value of the module; Unit: (K)
    pollinterval: A[SignalRW[float], ParamT()]  # default poll interval; Unit: (s)
    tolerance: A[SignalRW[float], ParamT()]  # convergence criterion


class Example_cryo_psi_ch(SECoPNodeDevice):
    """this is an example cryostat for the Frappy tutorial"""

    # Module Devices
    io: Lakeshoreio
    T: Temperatureloop

    # Node Properties
    equipment_id: A[SignalR[str], PropT()]
    firmware: A[SignalR[str], PropT()]
    description: A[SignalR[str], PropT()]
