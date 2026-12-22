# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
from .version import __version__ as __version__

from cap_inspector.cap_inspector import CapInspector
from cap_inspector.server_grpc.client import CapInspectorClient
