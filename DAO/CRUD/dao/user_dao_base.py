from abc import ABC, abstractmethod
from db.models.user import User

class UserDAOBase(ABC):
    @abstractmethod
    def add_user(self,user: User):
        pass
    
    @abstractmethod
    def get_all_user(self):
        pass