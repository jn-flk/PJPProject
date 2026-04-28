from enum import Enum
from .ErrorHandler import Errors

class DType(Enum):
    INT = "int"
    FLOAT = "float"
    BOOL = "bool"
    STRING = "string"
    FILE = "file"
    ERROR = "error"


class SymbolTable:
    def __init__(self, errors : Errors):
        self.variables = {}
        self.errors = errors
    def __setitem__(self, token, value):
        key = token.text
        if key in self.variables:
            self.errors.add(token, f"Variable '{key}' already declared.")
        else:
            self.variables[key] = value
        
    def __getitem__(self, token):
        key = token.text
        if key not in self.variables:
            self.errors.add(token, f"Variable '{key}' not declared.")
            return DType.ERROR
        
        return self.variables[key]
    
    def __str__(self):
        return self.variables

class CGSymbolTable:
    def __init__(self):
        self.variables = {}
        self.dtype_alias = {
            "int" : "I",
            "float" : "F",
            "bool" : "B",
            "string" : "S"
        }
    def __setitem__(self, key, value):
        self.variables[key] = self.dtype_alias[value]
        
    def __getitem__(self, key):
        return self.variables[key]
    
    def __str__(self):
        return self.variables