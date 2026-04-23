import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/lan/ws01_plumbing/src/py01_topic/install/py01_topic'
