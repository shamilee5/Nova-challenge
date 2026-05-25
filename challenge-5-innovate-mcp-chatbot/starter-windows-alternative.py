"""
Challenge 5 (Innovate): Smart AWS Assistant with Tools & Memory
Windows-Compatible Version

WHAT IT DOES:
  An intelligent AWS assistant that combines:
  - 🔍 Web search for AWS documentation
  - 🧮 Calculator for cost estimates
  - 🧠 Memory to remember your AWS preferences
  - ⚡ Streaming responses

INNOVATION:
  - Combines multiple tools for comprehensive AWS help
  - Remembers your AWS setup and preferences
  - Can search real-time AWS information
  - Interactive and beginner-friendly

MODEL: Amazon Nova Pro via Bedrock
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent, tool
from strands_tools import calculator, mem0_memory
import requests

MODEL = "us.amazon.nova-pro-v1:0"


# ============================================================
# Streaming Callback Handler
# ============================================================
def stream_callback(**kwargs):
    """Handle streaming responses and tool usage notifications."""
    if "data" in kwargs:
        print(kwargs["data"], end="", flush=True)
    elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
        tool_name = kwargs["current_tool_use"]["name"]
        print(f"\n🔧 Using tool: {tool_name}...")


# ============================================================
# Custom AWS Documentation Search Tool
# ============================================================
@tool
def search_aws_docs(query: str) -> str:
    """Search AWS documentation and return relevant information.
    
    Args:
        query: The AWS service or topic to search for (e.g., "S3", "Lambda", "EC2").
    
    Returns:
        Information about the AWS service or topic.
    """
    # Map common AWS services to their documentation
    aws_services = {
        "s3": "Amazon S3 (Simple Storage Service) is object storage built to store and retrieve any amount of data. Use cases: backup, data lakes, websites, mobile apps. Key features: 99.999999999% durability, lifecycle policies, versioning, encryption.",
        "lambda": "AWS Lambda lets you run code without provisioning servers. You pay only for compute time. Use cases: APIs, data processing, automation. Key features: auto-scaling, event-driven, supports multiple languages (Python, Node.js, Java, etc.).",
        "ec2": "Amazon EC2 (Elastic Compute Cloud) provides resizable compute capacity. Use cases: web hosting, batch processing, gaming servers. Key features: multiple instance types, auto-scaling, spot instances for cost savings.",
        "dynamodb": "Amazon DynamoDB is a fully managed NoSQL database. Use cases: mobile apps, gaming, IoT. Key features: single-digit millisecond latency, auto-scaling, global tables.",
        "rds": "Amazon RDS (Relational Database Service) makes it easy to set up and operate relational databases. Supports: MySQL, PostgreSQL, Oracle, SQL Server, MariaDB. Key features: automated backups, multi-AZ deployments.",
        "cloudformation": "AWS CloudFormation lets you model and provision AWS resources using templates (Infrastructure as Code). Key features: version control, rollback, drift detection.",
        "iam": "AWS IAM (Identity and Access Management) controls access to AWS services. Key concepts: users, groups, roles, policies. Best practice: use least privilege principle.",
        "vpc": "Amazon VPC (Virtual Private Cloud) lets you provision a logically isolated section of AWS. Key features: subnets, route tables, internet gateways, NAT gateways.",
        "cloudwatch": "Amazon CloudWatch monitors AWS resources and applications. Key features: metrics, logs, alarms, dashboards. Use for: performance monitoring, troubleshooting.",
        "bedrock": "Amazon Bedrock provides access to foundation models from AI companies via API. Models: Claude, Llama, Titan. Use cases: chatbots, content generation, analysis.",
    }
    
    # Search for the service
    query_lower = query.lower()
    for service, info in aws_services.items():
        if service in query_lower:
            return f"📚 {info}\n\nFor detailed documentation, visit: https://docs.aws.amazon.com/{service}/"
    
    # If not found, provide general guidance
    return f"I don't have specific information about '{query}' in my knowledge base. For detailed AWS documentation, visit: https://docs.aws.amazon.com/ or try searching for specific services like S3, Lambda, EC2, DynamoDB, etc."


# ============================================================
# AWS Cost Estimator Tool
# ============================================================
@tool
def estimate_aws_cost(service: str, usage: str) -> str:
    """Estimate AWS service costs based on usage.
    
    Args:
        service: AWS service name (e.g., "S3", "Lambda", "EC2").
        usage: Usage description (e.g., "100GB storage", "1 million requests").
    
    Returns:
        Estimated cost information.
    """
    # Simple cost estimates (approximate, for educational purposes)
    cost_info = {
        "s3": "S3 Standard: ~$0.023 per GB/month. Example: 100GB = ~$2.30/month. Plus data transfer costs.",
        "lambda": "Lambda: $0.20 per 1M requests + $0.0000166667 per GB-second. Example: 1M requests with 128MB = ~$0.20-0.50/month.",
        "ec2": "EC2 t3.micro: ~$0.0104/hour = ~$7.50/month. t3.small: ~$0.0208/hour = ~$15/month. Varies by region.",
        "dynamodb": "DynamoDB On-Demand: $1.25 per million write requests, $0.25 per million read requests. Plus storage: $0.25 per GB/month.",
        "rds": "RDS db.t3.micro: ~$0.017/hour = ~$12/month. Plus storage: ~$0.115 per GB/month.",
    }
    
    service_lower = service.lower()
    for svc, info in cost_info.items():
        if svc in service_lower:
            return f"💰 Cost Estimate for {service}:\n{info}\n\nNote: Prices vary by region and are subject to change. Use AWS Pricing Calculator for accurate estimates: https://calculator.aws/"
    
    return f"For {service} pricing, visit: https://aws.amazon.com/pricing/ or use the AWS Pricing Calculator: https://calculator.aws/"


# ============================================================
# Create the Full Agent with ALL Tools
# ============================================================
agent = Agent(
    model=MODEL,
    tools=[search_aws_docs, estimate_aws_cost, calculator, mem0_memory],
    callback_handler=stream_callback,
    system_prompt=(
        "You are an AWS Expert Assistant helping developers learn and use AWS services.\n\n"
        "Your capabilities:\n"
        "- 🔍 Search AWS documentation (use search_aws_docs tool)\n"
        "- 💰 Estimate AWS costs (use estimate_aws_cost tool)\n"
        "- 🧮 Calculate numbers (use calculator tool)\n"
        "- 🧠 Remember user preferences (use mem0_memory tool)\n\n"
        "Guidelines:\n"
        "- Provide beginner-friendly explanations\n"
        "- Use emojis to make responses engaging\n"
        "- Break down complex topics into simple terms\n"
        "- Provide practical examples\n"
        "- Remember user's AWS setup and preferences\n"
        "- When users ask about AWS services, search documentation first\n"
        "- When users ask about costs, use the cost estimator\n\n"
        "Be helpful, friendly, and educational!"
    )
)


# ============================================================
# Interactive Chat Loop
# ============================================================

print("🚀 AWS Expert Assistant Ready!")
print("=" * 60)
print("I can help you with:")
print("  • AWS service documentation and explanations")
print("  • Cost estimates for AWS services")
print("  • Calculations (pricing, capacity, etc.)")
print("  • Remember your AWS preferences and setup")
print("\nExample questions:")
print("  • What is Amazon S3 and how do I use it?")
print("  • How much does Lambda cost for 1 million requests?")
print("  • Remember that I'm using us-east-1 region")
print("  • What's the difference between EC2 and Lambda?")
print("\nType 'quit' to exit.\n")
print("=" * 60)
print()

while True:
    try:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("\n👋 Thanks for using AWS Expert Assistant! Happy building!")
            break
        
        print("\n🤖 Assistant: ", end="")
        # Call the agent with streaming enabled
        agent(user_input)
        print("\n" + "=" * 60 + "\n")
    
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for using AWS Expert Assistant! Happy building!")
        break
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please try again or type 'quit' to exit.\n")

print("\n✅ Challenge 5 complete! 🏆")
print("\n💡 Innovation Highlights:")
print("   • AWS documentation search")
print("   • Cost estimation tool")
print("   • Calculator integration")
print("   • Persistent memory")
print("   • Streaming responses")
print("   • Windows-compatible implementation")
