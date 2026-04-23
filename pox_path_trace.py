from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class PathTrace(object):

    def __init__(self, connection):
        self.connection = connection
        connection.addListeners(self)

    def _handle_PacketIn(self, event):
        packet = event.parsed
        in_port = event.port

        # Log packet path info
        log.info("Packet received at Switch %s from port %s",
                 event.dpid, in_port)

        # Simple hub behavior (forward to all except incoming port)
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        self.connection.send(msg)


def launch():
    """
    Starts the POX component
    """
    def start_switch(event):
        log.info("Controlling switch %s", event.connection.dpid)
        PathTrace(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)