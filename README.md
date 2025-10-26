# nginx-logs-archival-notify

Automated NGINX log archival to S3 with SNS email notifications.

## Overview
- EC2 (Ubuntu) runs NGINX and uploads access/error logs to S3.
- S3 triggers SNS topic → sends email alerts.

## Key AWS Services
| Service | Purpose |
|----------|----------|
| EC2 | Host NGINX and upload logs |
| S3 | Store logs |
| SNS | Send email notifications |
| IAM | Manage permissions |
| Lambda | (Optional) Customize SNS messages |

## Quick Start
1. Configure AWS CLI on EC2.
2. Copy `scripts/upload-nginx-logs.sh` to `/usr/local/bin/`.
3. Run the script or add it to cron.
4. Confirm SNS email delivery.

## Author
**Nalabotu Sai Sarad (Saisharath123)**  
Sai.sarath14@gmail.com
