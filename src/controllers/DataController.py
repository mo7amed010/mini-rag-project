from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignals
from .ProjectController import ProjectController
import re
import os

class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale = 1048576

    def validate_uploaded_file(self, file: UploadFile):
        if file.content_type not in self.app_setting.FILE_ALLOWED_TYPES:
            return False, ResponseSignals.FILE_TYPE_NOT_SUPPORTED.value

        if file.size > self.app_setting.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseSignals.FILE_MAX_EXCEEDED.value

        return True ,   ResponseSignals.FILE_VALIDATED_SUCCESS.value

    def generate_unique_file_path(self, original_name:str, project_id:str):
        random_key = self.generate_random_string()
        project_path = ProjectController().get_project_path(project_id=project_id)
        cleaned_name = self.get_clean_file_name(original_name=original_name)

        new_file_path =  os.path.join(
            project_path,
            random_key + "_" + cleaned_name
        )

        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path =  os.path.join(
                        project_path,
                        random_key + "_" + cleaned_name
                    )

        return new_file_path, random_key + "_" + cleaned_name


    def get_clean_file_name(self, original_name: str) -> str:

        cleaned_file_name = original_name.strip()

        # Replace spaces with underscores

        cleaned_file_name = re.sub(r'\s+', '_', cleaned_file_name)

        # Keep Arabic, English, numbers, underscores and dots

        cleaned_file_name = re.sub(

            r'[^\w.]',

            '',

            cleaned_file_name,

            flags=re.UNICODE

        )

        # Remove consecutive underscores

        cleaned_file_name = re.sub(r'_+', '_', cleaned_file_name)

        return cleaned_file_name

    