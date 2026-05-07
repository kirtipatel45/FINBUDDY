# about_us.py
# This file contains the project details for the About Us section of FinBuddy

def get_about_us_content():
    """
    Returns the content for the About Us page, including project-related details.
    """
    content = """
    <h1>About FinBuddy</h1>
    <p>FinBuddy is a comprehensive financial management suite designed to simplify personal finance management. It empowers users to track, manage, and optimize their financial activities with ease and efficiency.</p>

    <h2>Project Overview</h2>
    <p>FinBuddy is built as a modular application with the following key components:</p>

    <h3>1. IPO Manager</h3>
    <p>The IPO Manager module allows users to track and manage Initial Public Offerings (IPOs). Key features include:</p>
    <ul>
        <li>Fetching IPO details from screenshots using advanced OCR technology</li>
        <li>Database management for IPO data</li>
        <li>Excel export functionality for data analysis</li>
        <li>Web-based dashboard for easy access</li>
    </ul>

    <h3>2. Money Manager</h3>
    <p>The Money Manager is a web-based application for comprehensive personal finance tracking. It includes:</p>
    <ul>
        <li>Bank account management</li>
        <li>Debt tracking</li>
        <li>Dematerialized (Demat) account management</li>
        <li>IPO investment tracking</li>
        <li>Systematic Investment Plan (SIP) management</li>
        <li>Stock portfolio management</li>
        <li>Khatabook (ledger) functionality</li>
        <li>CSV import/export capabilities</li>
    </ul>

    <h3>3. Automated Communication Tools</h3>
    <p>FinBuddy includes automation tools for efficient communication:</p>
    <ul>
        <li><strong>Auto WhatsApp Messaging:</strong> Send invoices and notifications via WhatsApp</li>
        <li><strong>Bulk Email Sender:</strong> Automated email sending with PDF attachments</li>
    </ul>

    <h3>4. Data Processing Utilities</h3>
    <p>Various utilities for data handling and processing:</p>
    <ul>
        <li>Excel Merger: Combine multiple Excel files</li>
        <li>GST Number Scanner: Extract GST information</li>
        <li>Screenshot Cropper: Process and crop financial screenshots</li>
        <li>OCR Integration: Extract text from images for data entry</li>
    </ul>

    <h3>5. Dashboard and Analytics</h3>
    <p>Centralized dashboards for comprehensive financial overview:</p>
    <ul>
        <li>Master Dashboard: Main interface for all modules</li>
        <li>Complete Dashboard: Advanced analytics and reporting</li>
    </ul>

    <h2>Technology Stack</h2>
    <p>FinBuddy is built using Python with web frameworks like Flask for the backend, HTML/CSS/JavaScript for the frontend, and various libraries for data processing, OCR, and automation.</p>

    <h2>Goal</h2>
    <p>Our goal is to provide individuals and small businesses with powerful, user-friendly tools to take control of their finances, reduce manual work, and make informed financial decisions.</p>

    <p>For more information or support, please contact us.</p>
    """
    return content

# If this file is run directly, print the content
if __name__ == "__main__":
    print(get_about_us_content())
