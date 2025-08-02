import boto3
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_dynamodb_table():
    """Create DynamoDB table for URL mappings"""
    
    # Get AWS credentials
    aws_access_key_id = os.environ.get('AWS_ACCESS_KEY_ID')
    aws_secret_access_key = os.environ.get('AWS_SECRET_ACCESS_KEY')
    aws_region = os.environ.get('AWS_REGION', 'us-east-1')
    
    # Initialize DynamoDB client
    dynamodb = boto3.resource(
        'dynamodb',
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        region_name=aws_region
    )
    
    table_name = 'URLMappings'
    
    try:
        # Try to get the table first to see if it exists
        table = dynamodb.Table(table_name)
        table.load()
        print(f"✅ Table '{table_name}' already exists!")
        return
        
    except Exception:
        # Table doesn't exist, create it
        try:
            table = dynamodb.create_table(
                TableName=table_name,
                KeySchema=[
                    {
                        'AttributeName': 'short_url',
                        'KeyType': 'HASH'  # Partition key
                    }
                ],
                AttributeDefinitions=[
                    {
                        'AttributeName': 'short_url',
                        'AttributeType': 'S'
                    }
                ],
                BillingMode='PAY_PER_REQUEST'  # On-demand billing
            )
            
            # Wait for table to be created
            print(f"Creating table '{table_name}'...")
            table.wait_until_exists()
            print(f"✅ Table '{table_name}' created successfully!")
            
        except Exception as e:
            print(f"❌ Error creating table: {e}")

if __name__ == "__main__":
    create_dynamodb_table()
