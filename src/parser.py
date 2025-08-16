"""
OpenAPI/Swagger specification parser for the Flesh API Documentation Generator.

This module extracts and transforms OpenAPI specs into a structure optimized
for documentation generation with our biological metaphor system.
"""

import yaml 
import json 
from typing import Dict, List, Any, Optional 
from dataclasses import dataclass, field 
from pathlib import Path 

@dataclass 
class EndpointOrgan: 
    """
    Represents an API endpoint as a biological organ. 

    Why dataclasses: They gives us type hints, automatic __init__, 
    and clean data structures without boilerplate. Perfect for 
    representing parsed data. 
    """
    path: str 
    method: str 
    summary: str
    description: str 
    operation_id: Optional[str] = None 
    tags = List[str] = field(default_factory=list)
    parameters: List[Dict[str, Any]] = field(default_factory=list)
    request_body: Optional[Dict[str, Any]] = None 
    responses: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    security: List[Dict[str, Any]] = field(default_factory=list)

    @property
    def organ_type(self) -> str: 
        """Map HTTP methods to biological organ types."""
        organ_map = {
            'GET': 'sensory',           # Reading/observing 
            'POST': 'reproductive',     # Creating new entities
            'PUT': 'regenerative',      # Replacing/healing 
            'PATCH': 'adaptive',        # Modifying/evolving
            'DELETE': 'immune',         # Destroying threats
            'HEAD': 'nervous',          # Checking signals
            'OPTIONS': 'diagnostic'     # Testing capabilities
        }
        return organ_map.get(self.method.upper(), 'unknown')

    @property
    def health_status(self) -> str: 
        """Determine organ health based on response codes."""
        if not self.responses: 
            return 'dormant'
        
        # Check what response codes this endpoint can return
        codes = [int(code) for code in self.responses.keys() if code.isdigit()]

        if not codes: 
            return 'dormant'

    