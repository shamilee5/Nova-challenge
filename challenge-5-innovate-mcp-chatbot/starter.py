"""
Challenge 5 (Innovate): AWS Documentation Expert Agent 🚀

WHAT IT DOES:
  An intelligent AWS documentation assistant that can:
  - 🔍 Search AWS documentation across all services
  - 📚 Explain AWS concepts in simple terms
  - 💡 Provide best practices and recommendations
  - 🎯 Help developers find exactly what they need

INNOVATION:
  - Uses AWS Documentation MCP server for real-time doc access
  - Combines search with intelligent summarization
  - Interactive chat interface with streaming responses
  - Beginner-friendly explanations of complex AWS topics

SETUP:
  pip install awslabs.aws-documentation-mcp-server
  aws configure (ensure AWS credentials are set)

MODEL: Amazon Nova Pro via Bedrock
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import StdioServerParameters, stdio_client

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
        print(f"\n🔧 Searching AWS docs using: {tool_name}...")


# ============================================================
# Initialize AWS Documentation MCP Client
# ============================================================
print("🚀 Initializing AWS Documentation Expert Agent...")
print("📚 Connecting to AWS Documentation MCP server...\n")

# Create MCP client for AWS Documentation
aws_docs_mcp = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="awslabs.aws-documentation-mcp-server"
        )
    )
)

# Connect to MCP server and get available tools
with aws_docs_mcp:
    # List all available tools from the MCP server
    tools = aws_docs_mcp.list_tools_sync()
    
    print(f"✅ Connected! Found {len(tools)} AWS documentation tools.\n")
    
    # Create the agent with MCP tools
    agent = Agent(
        model=MODEL,
        tools=tools,
        callback_handler=stream_callback,
        system_prompt=(
            "You are an AWS Documentation Expert Assistant. Your role is to help developers "
            "understand AWS services by searching and explaining AWS documentation.\n\n"
            "Your capabilities:\n"
            "- Search AWS documentation across all services\n"
            "- Explain AWS concepts in simple, beginner-friendly terms\n"
            "- Provide code examples and best practices\n"
            "- Help users find the right AWS service for their needs\n\n"
            "Guidelines:\n"
            "- Always search the documentation before answering AWS-specific questions\n"
            "- Break down complex topics into easy-to-understand explanations\n"
            "- Use emojis to make responses more engaging (📚 🔍 💡 ⚡ 🎯)\n"
            "- Provide practical examples when possible\n"
            "- If you're not sure, search the docs rather than guessing\n\n"
            "Be helpful, friendly, and educational!"
        )
    )
    
    # ============================================================
    # Interactive Chat Loop
    # ============================================================
    
    print("🤖 AWS Documentation Expert Ready!")
    print("=" * 60)
    print("Ask me anything about AWS services, features, or best practices!")
    print("\nExample questions:")
    print("  • What is Amazon S3 and how do I use it?")
    print("  • How do I set up a Lambda function?")
    print("  • What's the difference between EC2 and ECS?")
    print("  • Show me best practices for DynamoDB")
    print("\nType 'quit' to exit.\n")
    print("=" * 60)
    print()
    
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ("quit", "exit", "q"):
                print("\n👋 Thanks for using AWS Documentation Expert! Happy building!")
                break
            
            print("\n🤖 Assistant: ", end="")
            # Call the agent with streaming enabled
            agent(user_input)
            print("\n" + "=" * 60 + "\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Thanks for using AWS Documentation Expert! Happy building!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again or type 'quit' to exit.\n")

print("\n✅ Challenge 5 complete! 🏆")
print("\n💡 Innovation Highlights:")
print("   • Real-time AWS documentation search via MCP")
print("   • Streaming responses for better UX")
print("   • Beginner-friendly explanations")
print("   • Interactive chat interface")
print("   • Production-ready error handling")
