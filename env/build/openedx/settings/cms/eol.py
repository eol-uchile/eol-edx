# -*- coding: utf-8 -*-
import os
from cms.envs.production import *

####### Settings common to LMS and CMS
from xmodule.modulestore.modulestore_settings import update_module_store_settings

# Load module store settings from config files
update_module_store_settings(MODULESTORE, doc_store_settings=DOC_STORE_CONFIG)

# Change syslog-based loggers which don't work inside docker containers
LOGGING["formatters"]["json"] = {
    "()": "pythonjsonlogger.jsonlogger.JsonFormatter",
}
LOGGING["handlers"]["json"] = {
    "level": "INFO",
    "class": "logging.StreamHandler",
    "formatter": "json",
}
LOGGING["loggers"][""]["handlers"] = ["json"]
LOGGING["handlers"]["local"] = {"class": "logging.NullHandler"}
if ENV_TOKENS.get("LOGGING_TRACKING") and ENV_TOKENS["LOGGING_TRACKING"].get("host"):
    LOGGING["formatters"]["fluentd_simple"] = {
        "()": "fluent.handler.FluentRecordFormatter",
        "format": {},
    }
    LOGGING["handlers"]["tracking"] = {
        "tag": "tracking",
        "level": "DEBUG",
        "formatter": "fluentd_simple",
        "class": "fluent.handler.FluentHandler",
        "host": ENV_TOKENS["LOGGING_TRACKING"]["host"],
        "port": ENV_TOKENS["LOGGING_TRACKING"]["port"],
    }
else:
    LOGGING["handlers"]["tracking"] = {"class": "logging.NullHandler"}
LOGGING["loggers"]["tracking"]["handlers"] = ["console", "tracking"]

# Preserve staticfiles cache KEY_PREFIX from ENV_TOKENS
if ENV_TOKENS.get("CACHES", {}).get("staticfiles", {}).get("KEY_PREFIX"):
    CACHES["staticfiles"]["KEY_PREFIX"] = ENV_TOKENS["CACHES"]["staticfiles"]["KEY_PREFIX"]

######## End of settings common to LMS and CMS

######## Common CMS settings

# Create folders if necessary
if not os.path.exists(MEDIA_ROOT):
    os.makedirs(MEDIA_ROOT)

######## End of common CMS settings
