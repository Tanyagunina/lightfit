from django.db import models
from accounts.models import BaseModel

class TestModel(BaseModel):
    name = models.CharField(max_length=100)
    
    class Meta:
        db_table = 'test_models'
    
    def __str__(self):
        return self.name