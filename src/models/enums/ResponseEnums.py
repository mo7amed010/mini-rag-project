from enum import Enum

class ResponseSignals(Enum):
    FILE_VALIDATED_SUCCESS = "file_validate_successfully"
    FILE_MAX_EXCEEDED = "file_size_exceeded"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_UPLOAD_SUCCESS = "file_upload_success" 
    FILE_UPLOAD_FAILED= "file_upload_failed"
    FILE_PROCESS_FAILED = "file_process_failed"
    FILE_PROCESS_SUCCESS = ""   