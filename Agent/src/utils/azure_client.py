"""Azure OpenAI client wrapper."""

from typing import List, Dict, Any, Optional
from openai import AzureOpenAI
from config.settings import settings


class AzureOpenAIClient:
    """Wrapper for Azure OpenAI API."""
    
    def __init__(self):
        """Initialize Azure OpenAI client."""
        self.client = AzureOpenAI(
            api_key=settings.azure_openai_api_key,
            api_version=settings.azure_openai_api_version,
            azure_endpoint=settings.azure_openai_endpoint
        )
        self.deployment_name = settings.azure_openai_deployment_name
    
    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        temperature: float = None,
        max_tokens: int = None,
        **kwargs
    ) -> str:
        """Get chat completion from Azure OpenAI."""
        
        if temperature is None:
            temperature = settings.model_temperature
        if max_tokens is None:
            max_tokens = settings.model_max_tokens
        
        try:
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"Error in chat completion: {e}")
            return ""
    
    def analyze_resource_security(
        self,
        resource_type: str,
        resource_properties: Dict[str, Any],
        baseline_info: str
    ) -> str:
        """Analyze resource security using AI."""
        
        system_prompt = """You are an expert cloud security analyst specializing in Azure infrastructure.
        Analyze the given resource configuration against security best practices and provide recommendations."""
        
        user_prompt = f"""
        Resource Type: {resource_type}
        
        Current Configuration:
        {resource_properties}
        
        Security Baseline Requirements:
        {baseline_info}
        
        Please analyze the configuration and provide:
        1. Security issues identified
        2. Specific recommendations
        3. Priority level for each issue
        """
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        return self.chat_completion(messages)
    
    def generate_remediation(
        self,
        finding: Dict[str, Any]
    ) -> str:
        """Generate detailed remediation steps using AI."""
        
        system_prompt = """You are an expert Azure infrastructure engineer.
        Generate clear, actionable remediation steps for security issues in IaC code."""
        
        user_prompt = f"""
        Security Finding:
        - Title: {finding.get('title')}
        - Description: {finding.get('description')}
        - Resource: {finding.get('resource_name')} ({finding.get('resource_type')})
        - Current Value: {finding.get('current_value')}
        - Expected Value: {finding.get('expected_value')}
        
        Generate specific remediation steps including:
        1. What needs to be changed
        2. Exact code changes (if applicable)
        3. Any additional considerations
        """
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        return self.chat_completion(messages)
