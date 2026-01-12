"""Sample script to populate the KB with example articles."""
from kb_manager import KBArticle, KBArticleManager
from vector_search import VectorSearch
from rich.console import Console

console = Console()

# Sample KB articles
SAMPLE_ARTICLES = [
    {
        "title": "How to Reset Your Password",
        "content": """# Password Reset Guide

If you've forgotten your password or need to reset it for security reasons, follow these steps:

## Steps to Reset Password

1. **Navigate to Login Page**: Go to the login page of your account
2. **Click 'Forgot Password'**: Look for the "Forgot Password" link below the login form
3. **Enter Email**: Enter your registered email address
4. **Check Email**: You'll receive a password reset link within 5 minutes
5. **Create New Password**: Click the link and create a new strong password

## Password Requirements

- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character (@, #, $, etc.)

## Troubleshooting

**Not receiving email?**
- Check spam/junk folder
- Verify email address is correct
- Wait 10 minutes before requesting again
- Contact support if still not received

**Link expired?**
- Reset links expire after 24 hours
- Request a new reset link

## Security Tips

- Never share your password
- Use a unique password for each account
- Consider using a password manager
- Enable two-factor authentication for extra security
""",
        "category": "Account",
        "subcategory": "Security",
        "tags": ["password", "security", "login", "account", "reset"],
        "product": "User Management",
        "priority": "high"
    },
    {
        "title": "Billing and Payment Issues",
        "content": """# Billing and Payment Support

Common billing questions and solutions for payment issues.

## Viewing Your Bill

1. Log into your account
2. Navigate to **Billing** section
3. Click **View Invoices**
4. Download or print as needed

## Payment Methods

We accept the following payment methods:
- Credit Cards (Visa, MasterCard, AmEx)
- Debit Cards
- PayPal
- Bank Transfer (for enterprise customers)

## Updating Payment Information

1. Go to **Account Settings**
2. Select **Payment Methods**
3. Click **Add New** or **Edit** existing
4. Enter new payment details
5. Click **Save**

## Common Issues

### Payment Failed
- Verify card details are correct
- Check if card is expired
- Ensure sufficient funds
- Contact your bank if declined

### Duplicate Charges
- Check if multiple accounts exist
- Review subscription settings
- Contact support for refund within 30 days

### Billing Cycle Changes
- Changes take effect next billing period
- Prorated amounts calculated automatically
- Contact support for custom arrangements

## Refund Policy

- Full refund within 14 days of purchase
- Partial refunds for annual plans (prorated)
- No refunds for violation of terms
- Processing time: 5-10 business days

## Need Help?

Contact our billing team:
- Email: billing@support.com
- Phone: 1-800-BILLING
- Hours: Mon-Fri 9AM-6PM EST
""",
        "category": "Billing",
        "subcategory": "Payments",
        "tags": ["billing", "payment", "invoice", "refund", "credit card"],
        "product": "Billing System",
        "priority": "high"
    },
    {
        "title": "API Integration Guide",
        "content": """# API Integration Guide

Complete guide for integrating with our REST API.

## Getting Started

### Prerequisites
- Active account
- API key (generate in Developer Settings)
- Basic knowledge of REST APIs
- HTTPS capable client

### Authentication

All API requests require authentication using an API key:

```
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json
```

### Base URL
```
https://api.example.com/v1/
```

## Common Endpoints

### GET /users
Retrieve user information

**Parameters:**
- `id` (optional): User ID
- `email` (optional): User email

**Response:**
```json
{
  "id": "12345",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### POST /tickets
Create a new support ticket

**Body:**
```json
{
  "subject": "Issue subject",
  "description": "Detailed description",
  "priority": "high",
  "category": "technical"
}
```

### PUT /tickets/:id
Update an existing ticket

## Rate Limits

- 100 requests per minute (standard)
- 1000 requests per minute (enterprise)
- 429 status code when exceeded

## Error Codes

- `400` - Bad Request: Invalid parameters
- `401` - Unauthorized: Invalid API key
- `403` - Forbidden: Insufficient permissions
- `404` - Not Found: Resource doesn't exist
- `429` - Too Many Requests: Rate limit exceeded
- `500` - Internal Server Error: Contact support

## Best Practices

1. **Cache responses** when appropriate
2. **Handle rate limits** with exponential backoff
3. **Validate data** before sending
4. **Use webhooks** for real-time updates
5. **Keep API keys secure** - never commit to code

## SDKs Available

- Python: `pip install example-api`
- JavaScript: `npm install example-api`
- Ruby: `gem install example-api`
- Java: Maven/Gradle available

## Support

- API Documentation: docs.example.com/api
- Developer Forum: forum.example.com
- Email: api-support@example.com
""",
        "category": "Technical",
        "subcategory": "API",
        "tags": ["api", "integration", "developer", "rest", "authentication"],
        "product": "API Platform",
        "priority": "medium"
    },
    {
        "title": "Mobile App Troubleshooting",
        "content": """# Mobile App Troubleshooting Guide

Solutions for common mobile app issues on iOS and Android.

## App Won't Open

### iOS
1. Force close the app (swipe up from app switcher)
2. Restart your iPhone
3. Check for app updates in App Store
4. Reinstall the app if needed

### Android
1. Force stop the app (Settings > Apps > [App Name] > Force Stop)
2. Clear app cache (Settings > Apps > [App Name] > Storage > Clear Cache)
3. Restart your device
4. Check for updates in Google Play Store
5. Reinstall if issue persists

## Login Issues

**Can't log in?**
1. Verify username/email is correct
2. Reset password if forgotten
3. Check internet connection
4. Try logging in via web browser
5. Clear app data (warning: removes local data)

**Two-factor authentication issues?**
- Ensure time on device is correct (auto-sync)
- Regenerate backup codes
- Use SMS option if authenticator app fails

## Sync Problems

**Data not syncing?**
1. Check internet connection (WiFi or cellular)
2. Enable background app refresh
3. Force sync: Pull down to refresh
4. Log out and log back in
5. Check if sync is enabled in settings

## Performance Issues

**App is slow or freezing?**
1. Close other apps to free memory
2. Clear app cache
3. Check available storage (need at least 1GB free)
4. Update to latest version
5. Restart device

**Battery draining fast?**
1. Disable background refresh
2. Reduce sync frequency
3. Lower screen brightness
4. Check for app updates
5. Enable battery saver mode

## Push Notifications

**Not receiving notifications?**

### iOS
1. Settings > Notifications > [App Name] > Enable
2. Check Do Not Disturb is off
3. Check Focus modes aren't blocking

### Android
1. Settings > Apps > [App Name] > Notifications > Enable
2. Check battery optimization isn't blocking
3. Ensure Do Not Disturb is off

## Installation Issues

**Can't download/install?**
1. Check available storage space
2. Verify internet connection
3. Restart device and retry
4. Check if device meets minimum requirements:
   - iOS 14+ for iPhone
   - Android 8.0+ for Android
5. Clear app store cache

## Error Messages

**"Network Error"**
- Check internet connection
- Try switching between WiFi and cellular
- Check if service is down (status.example.com)

**"Storage Full"**
- Free up device storage
- Clear app cache
- Delete unused apps

**"Update Required"**
- Update to latest version from app store
- May need to update device OS first

## Still Need Help?

1. Check app version (should be latest)
2. Note your device model and OS version
3. Screenshot the error message
4. Contact support with details above

**Contact:**
- In-app: Settings > Help > Contact Support
- Email: mobile-support@example.com
- Include: Device type, OS version, app version, error description
""",
        "category": "Technical",
        "subcategory": "Mobile",
        "tags": ["mobile", "app", "ios", "android", "troubleshooting", "installation"],
        "product": "Mobile App",
        "priority": "high"
    },
    {
        "title": "Data Export and Privacy",
        "content": """# Data Export and Privacy Guide

Information about exporting your data and managing privacy settings.

## Exporting Your Data

You have the right to export all your data at any time.

### How to Export

1. Log into your account
2. Go to **Settings** > **Privacy & Security**
3. Click **Export Data**
4. Select data types to export:
   - Profile information
   - Activity history
   - Messages and communications
   - Files and documents
   - Settings and preferences
5. Click **Request Export**
6. Receive email when ready (usually within 24 hours)
7. Download ZIP file (link expires in 7 days)

### What's Included

Your export includes:
- Account information (JSON format)
- User-generated content
- Activity logs
- Metadata (timestamps, IP addresses, etc.)
- Files in original format

### Export Format

- Structured data: JSON
- Documents: Original format (PDF, DOCX, etc.)
- Images: Original format (JPG, PNG, etc.)
- Includes README.txt with structure explanation

## Privacy Settings

### Visibility Controls

**Profile Visibility**
- Public: Anyone can see
- Private: Only connections can see
- Custom: Choose specific people

**Activity Status**
- Show when online
- Show last seen
- Hide all activity

### Data Collection

**What We Collect**
- Account information (required)
- Usage data (optional - can be disabled)
- Device information (for security)
- Location data (optional - can be disabled)

**Managing Data Collection**
1. Settings > Privacy > Data Collection
2. Toggle each option:
   - Analytics data
   - Crash reports
   - Usage statistics
   - Location services
3. Changes take effect immediately

### Third-Party Access

**Managing Connected Apps**
1. Settings > Privacy > Connected Apps
2. Review list of authorized apps
3. Revoke access for any app
4. View permissions granted to each

**Permissions to Review:**
- Read access
- Write access
- Delete capability
- Sharing permissions

## Deleting Your Data

### Delete Specific Items
- Individual messages: Click and select "Delete"
- Files: Go to Files > Select > Delete
- Activity: Privacy > Activity History > Clear

### Delete Account

**Warning: This is permanent and cannot be undone**

1. Settings > Account > Delete Account
2. Confirm you understand the consequences
3. Enter password
4. Select reason (optional feedback)
5. Click **Permanently Delete Account**

**What Happens:**
- Account deleted within 30 days (grace period)
- Can cancel deletion during grace period
- All data permanently removed after 30 days
- Some data retained for legal compliance (90 days)

## GDPR Rights

If you're in the EU/EEA, you have additional rights:

1. **Right to Access**: Request copy of your data
2. **Right to Rectification**: Correct inaccurate data
3. **Right to Erasure**: Delete your data
4. **Right to Restrict Processing**: Limit how we use data
5. **Right to Data Portability**: Export in machine-readable format
6. **Right to Object**: Object to certain processing

**To Exercise Rights:**
- Email: privacy@example.com
- Include: Full name, email, specific request
- Response time: Within 30 days

## Data Security

**How We Protect Your Data:**
- End-to-end encryption for sensitive data
- Secure servers with 24/7 monitoring
- Regular security audits
- GDPR and CCPA compliant
- SOC 2 Type II certified

**Your Responsibility:**
- Use strong passwords
- Enable two-factor authentication
- Don't share credentials
- Log out on shared devices
- Report suspicious activity

## Contact Privacy Team

For privacy-related questions:
- Email: privacy@example.com
- Data Protection Officer: dpo@example.com
- Response time: 5-7 business days
- Urgent issues: Mark subject as "URGENT"

**Include in Request:**
- Your name and account email
- Nature of request
- Specific data or access requested
- Any relevant deadlines
""",
        "category": "Privacy",
        "subcategory": "Data Management",
        "tags": ["privacy", "data export", "gdpr", "security", "data deletion", "compliance"],
        "product": "Privacy Center",
        "priority": "medium"
    }
]


def populate_kb():
    """Populate KB with sample articles."""
    kb_manager = KBArticleManager()
    vector_search = VectorSearch()
    
    console.print("\n[bold]Populating Knowledge Base with sample articles...[/bold]\n")
    
    success_count = 0
    for i, article_data in enumerate(SAMPLE_ARTICLES, 1):
        try:
            # Generate article ID
            article_id = f"KB-{str(i).zfill(8)}"
            
            # Create article
            article = KBArticle(
                article_id=article_id,
                title=article_data["title"],
                content=article_data["content"],
                category=article_data["category"],
                subcategory=article_data.get("subcategory"),
                tags=article_data.get("tags", []),
                author="System",
                product=article_data.get("product"),
                priority=article_data.get("priority", "medium")
            )
            
            # Save article
            if kb_manager.add_article(article):
                console.print(f"[green]✓[/green] Added: {article.title}")
                
                # Index for search
                if vector_search.index_article(article):
                    console.print(f"  [dim]↳ Indexed successfully[/dim]")
                    success_count += 1
                else:
                    console.print(f"  [yellow]↳ Warning: Indexing failed[/yellow]")
            else:
                console.print(f"[red]✗[/red] Failed to add: {article_data['title']}")
                
        except Exception as e:
            console.print(f"[red]Error processing article {i}: {e}[/red]")
    
    console.print(f"\n[bold green]Successfully added and indexed {success_count} articles![/bold green]")
    console.print("\n[cyan]You can now:[/cyan]")
    console.print("  • List articles: python cli.py kb list")
    console.print("  • Ask questions: python cli.py ask 'your question'")
    console.print("  • Interactive chat: python cli.py ask --interactive")


if __name__ == "__main__":
    populate_kb()
