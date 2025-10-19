#!/usr/bin/env python3
# main.py - Basic email notification bot for testing deployment

import smtplib
import time
import logging
import socket
from datetime import datetime
from email.mime.text import MimeText
from email.mime.multipart import MimeMultipart
import os

# Setup logging
log_file = os.path.join(os.path.dirname(__file__), 'app.log')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

class EmailBot:
    def __init__(self):
        # Email configuration - UPDATE THESE!
        self.smtp_server = "mail.mjisc.com"  # or your email provider
        self.smtp_port = 465
        self.email_from = "_mainaccount@mjisc.com" # UPDATE THIS
        self.email_to = "mjaay115@gmail.com"    # UPDATE THIS  
        self.email_password = "T@ra300321"  # UPDATE THIS - use App Password, not regular password!
        
        self.heartbeat_count = 0
        
    def send_email(self, subject, message):
        """Send an email notification"""
        try:
            # Create message
            msg = MimeMultipart()
            msg['From'] = self.email_from
            msg['To'] = self.email_to
            msg['Subject'] = subject
            
            # Add message body
            msg.attach(MimeText(message, 'plain'))
            
            # Create server connection and send
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()  # Enable security
            server.login(self.email_from, self.email_password)
            text = msg.as_string()
            server.sendmail(self.email_from, self.email_to, text)
            server.quit()
            
            logging.info(f"Email sent successfully: {subject}")
            return True
            
        except Exception as e:
            logging.error(f"Failed to send email: {e}")
            return False
    
    def run(self):
        """Main bot loop"""
        logging.info("=== Email Bot Started ===")
        logging.info(f"Hostname: {socket.gethostname()}")
        logging.info(f"Python version: {os.sys.version}")
        logging.info(f"Working directory: {os.getcwd()}")
        
        # Send startup email
        startup_subject = "🤖 Bot Deployed Successfully!"
        startup_message = f"""
Hello from your automated bot!

✅ Deployment was successful!
🕒 Started at: {datetime.now()}
🏠 Server: {socket.gethostname()}
📁 Directory: {os.getcwd()}

Your GitHub-to-iFastNet deployment pipeline is working! 
This bot will send you heartbeat emails every 10 minutes.

Next steps:
1. Check the logs in /home/mjisccom/Bots/app.log
2. Verify the process is running with: ps aux | grep main.py
3. Make another commit to test the auto-update!

Bot is now running... 🚀
        """
        
        if self.send_email(startup_subject, startup_message):
            logging.info("Startup email sent successfully")
        else:
            logging.warning("Failed to send startup email - check email configuration")
        
        # Main loop
        while True:
            try:
                self.heartbeat_count += 1
                current_time = datetime.now()
                
                logging.info(f"Heartbeat #{self.heartbeat_count} - {current_time}")
                
                # Send heartbeat email every 10 minutes
                if self.heartbeat_count % 10 == 0:  # Every 10th heartbeat (10 minutes if 1 minute sleep)
                    subject = f"❤️ Bot Heartbeat #{self.heartbeat_count}"
                    message = f"""
Bot is still running smoothly!

🔄 Heartbeat: #{self.heartbeat_count}
🕒 Time: {current_time}
⏰ Uptime: {self.heartbeat_count} minutes
🏠 Server: {socket.gethostname()}

Everything is working correctly! ✅
                    """
                    self.send_email(subject, message)
                
                # Wait 1 minute between cycles
                time.sleep(60)
                
            except KeyboardInterrupt:
                logging.info("Bot stopped by user")
                break
            except Exception as e:
                logging.error(f"Error in main loop: {e}")
                # Try to send error email
                error_subject = "🚨 Bot Error!"
                error_message = f"The bot encountered an error:\n\n{str(e)}\n\nTime: {datetime.now()}"
                self.send_email(error_subject, error_message)
                time.sleep(300)  # Wait 5 minutes before retrying

if __name__ == "__main__":
    bot = EmailBot()
    bot.run()