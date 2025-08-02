# 🌐 Cloud-Based URL Shortener

A simple serverless URL shortening web application built using AWS Lambda, API Gateway, and DynamoDB. It allows users to convert long URLs into short, shareable links like `https://short.ly/xyz123`.

---

## 🔧 Tech Stack

- **Frontend**: Built using [Bolt](https://boltai.com)
- **Backend**: 
  - AWS **Lambda** (serverless compute)
  - AWS **API Gateway** (to expose REST endpoints)
  - AWS **DynamoDB** (NoSQL database for storing short URLs)

---

## 💡 Features

- Shorten any long URL
- Automatically generate a unique short code
- Redirect short URL to the original long URL
- Built entirely using **serverless** architecture (no EC2/servers)
- Scalable and cost-efficient
- Click tracking and analytics
- Mobile-friendly responsive design
- URL validation and error handling

---

## 📁 Project Structure

```
url-shortener/
├── lambda/
│   ├── shortenUrl.py          # Lambda function to create short URLs
│   ├── redirectUrl.py         # Lambda function to handle redirects
│   └── requirements.txt       # Python dependencies for Lambda
├── frontend/
│   ├── index.html            # Main page (Bolt-generated)
│   ├── result.html           # Result display page
│   ├── admin.html            # Admin panel
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
├── infrastructure/
│   ├── cloudformation.yaml   # AWS infrastructure as code
│   └── api-gateway.yaml      # API Gateway configuration
├── app.py                    # Local development Flask app
├── setup_dynamodb.py         # DynamoDB table creation script
└── README.md
```

---

## ⚙️ Setup Guide

### Prerequisites
- AWS Account with appropriate permissions
- AWS CLI configured
- Python 3.9+ (for Lambda functions)
- Node.js (for frontend deployment)

### 1. Create DynamoDB Table

#### Using AWS Console:
- **Table Name**: `ShortUrls`
- **Partition Key**: `shortCode` (String)
- **Billing Mode**: On-demand
- Other Attributes:
  - `longUrl` (String)
  - `createdAt` (Number)
  - `clickCount` (Number)

#### Using AWS CLI:
```bash
aws dynamodb create-table \
    --table-name ShortUrls \
    --attribute-definitions \
        AttributeName=shortCode,AttributeType=S \
    --key-schema \
        AttributeName=shortCode,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST \
    --region us-east-1
```

---

### 2. Create Lambda Functions

#### a. shortenUrl Function
**Purpose**: Generate short URLs from long URLs

**Runtime**: Python 3.9
**Handler**: `shortenUrl.lambda_handler`

### Shorten URL

```bash
curl -X POST https://your-api-id.execute-api.us-east-1.amazonaws.com/shortenUrl \
-H "Content-Type: application/json" \
-d '{"longUrl": "https://youtube.com"}'
```

**Response**:
```json
{
    "shortUrl": "https://short.ly/abc123",
    "shortCode": "abc123"
}
```

### Access Short URL

```bash
curl -L https://your-api-id.execute-api.us-east-1.amazonaws.com/abc123
```

**Response**: `301 Redirect` to `https://youtube.com`

---

## 🚀 Deployment Steps

### 1. Package Lambda Functions
```bash
# Create deployment packages
cd lambda/
zip -r shortenUrl.zip shortenUrl.py
zip -r redirectUrl.zip redirectUrl.py
```

### 2. Deploy using AWS CLI
```bash
# Create shortenUrl function
aws lambda create-function \
    --function-name shortenUrl \
    --runtime python3.9 \
    --role arn:aws:iam::account:role/lambda-execution-role \
    --handler shortenUrl.lambda_handler \
    --zip-file fileb://shortenUrl.zip

# Create redirectUrl function
aws lambda create-function \
    --function-name redirectUrl \
    --runtime python3.9 \
    --role arn:aws:iam::account:role/lambda-execution-role \
    --handler redirectUrl.lambda_handler \
    --zip-file fileb://redirectUrl.zip
```

### 3. Deploy API Gateway
```bash
# Deploy API Gateway stage
aws apigateway create-deployment \
    --rest-api-id your-api-id \
    --stage-name prod
```

---

## 💰 Cost Estimation

For **1 million URL shortenings per month**:

| Service | Usage | Cost |
|---------|--------|------|
| Lambda | 2M invocations | ~$0.40 |
| API Gateway | 1M requests | ~$3.50 |
| DynamoDB | 1M writes, 2M reads | ~$1.50 |
| **Total** | | **~$5.40/month** |

---

## 🔒 Security Considerations

- **Input Validation**: Validate URLs before processing
- **Rate Limiting**: Implement API throttling
- **CORS**: Configure proper CORS policies
- **IAM Roles**: Use least-privilege access
- **URL Validation**: Check for malicious URLs

---

## 📊 Monitoring & Analytics

### CloudWatch Metrics
- Lambda function duration and errors
- API Gateway request count and latency
- DynamoDB read/write capacity

### Custom Metrics
- Click tracking per short URL
- Geographic distribution of clicks
- Popular domains being shortened

---

## 🛠️ Local Development

For local testing, you can run the Flask version:

```bash
# Install dependencies
pip install -r requirements.txt

# Run local server
python app.py
```

The application will be available at `http://localhost:5000`

---

## 🔧 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AWS_REGION` | AWS region for services | Yes |
| `DYNAMODB_TABLE` | DynamoDB table name | Yes |
| `API_DOMAIN` | Custom domain for short URLs | No |

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/url-shortener/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/url-shortener/discussions)

---

**Built with ❤️ using AWS Serverless Architecture**
