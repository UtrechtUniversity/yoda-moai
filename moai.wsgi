# In Yoda, the moai.wsgi file is installed via the Yoda playbook. This
# is a copy for use outside of Yoda (e.g. a standalone development or
# test server)).
#
import configparser
import os
import sys

from paste.deploy import loadapp
from logging.config import fileConfig

config_file = os.path.join(os.path.abspath(os.path.dirname(__file__)),
                           'settings.ini')

try:
    fileConfig(config_file)
except (configparser.NoSectionError,KeyError):
    # no logging configured
    pass

application = loadapp('config:%s' % config_file)
