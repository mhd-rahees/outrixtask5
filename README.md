# AWS Lambda Monitoring with CloudWatch & SNS (OutriX Task 5)

## 📌 Overview
This project is part of my OutriX Cloud Computing Internship (Task 5).  
It demonstrates real-time monitoring of an AWS Lambda function using CloudWatch alarms and instant email alerts via SNS.

## 🛠 Tech Stack
- AWS Lambda
- Amazon CloudWatch
- Amazon SNS
- Python 3.9

## ⚙️ Setup Steps
1. **Create Lambda Function**
   - Runtime: Python 3.x
   - Handler: `lambda_function.lambda_handler`
   - Upload `lambda_function.py`

2. **Create CloudWatch Alarm**
   - Metric: Lambda Errors
   - Threshold: ≥ 1 error in 1 minute
   - Action: Send to SNS topic

3. **Setup SNS Topic & Subscription**
   - Protocol: Email
   - Confirm subscription via email link

4. **Trigger a Test Error**
   - Use `test_event.json` with `"fail": true`
   - Or call API with `?fail=true`
   - Lambda will raise an intentional error

5. **Check Alarm & Email**
   - CloudWatch alarm changes to **ALARM**
   - SNS sends instant email notification

## 📷 Screenshots
Place screenshots in the `screenshots` folder:
- alarm-ok.png
- alarm-triggered.png
- sns-email.png

## 🔗 Live Demo Video
[LinkedIn Post Link](https://www.linkedin.com/in/yourprofile/)

## 📄 License
MIT License
