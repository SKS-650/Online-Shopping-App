from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.conf import settings


class Command(BaseCommand):
    help = 'Test email configuration by sending a test email'

    def add_arguments(self, parser):
        parser.add_argument(
            'email',
            type=str,
            help='Email address to send test email to'
        )

    def handle(self, *args, **options):
        email = options['email']
        
        self.stdout.write(self.style.WARNING('Testing Email Configuration...'))
        self.stdout.write('=' * 50)
        
        # Show current settings
        self.stdout.write(f'\nEmail Backend: {settings.EMAIL_BACKEND}')
        self.stdout.write(f'Email Host: {settings.EMAIL_HOST}')
        self.stdout.write(f'Email Port: {settings.EMAIL_PORT}')
        self.stdout.write(f'Email Use TLS: {settings.EMAIL_USE_TLS}')
        self.stdout.write(f'From Email: {settings.DEFAULT_FROM_EMAIL}')
        self.stdout.write(f'Sending to: {email}')
        self.stdout.write('=' * 50)
        
        try:
            send_mail(
                subject='ShopNepal - Test Email',
                message='This is a test email from ShopNepal to verify email configuration.',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                html_message='''
                <html>
                    <body style="font-family: Arial, sans-serif;">
                        <h2 style="color: #7c3aed;">ShopNepal Test Email ✅</h2>
                        <p>If you're seeing this, your email configuration is working correctly!</p>
                        <p><strong>Details:</strong></p>
                        <ul>
                            <li>Email Backend: {}</li>
                            <li>From: {}</li>
                            <li>Sent At: {}</li>
                        </ul>
                        <p style="color: #666; font-size: 12px;">This is a test email from your ShopNepal password reset system.</p>
                    </body>
                </html>
                '''.format(
                    settings.EMAIL_BACKEND,
                    settings.DEFAULT_FROM_EMAIL,
                    __import__('django.utils.timezone', fromlist=['now']).now()
                ),
                fail_silently=False,
            )
            
            self.stdout.write(
                self.style.SUCCESS('\n✅ Test email sent successfully!')
            )
            self.stdout.write(f'\nCheck your email at: {email}')
            self.stdout.write('\nIf you didn\'t receive the email:')
            self.stdout.write('1. Check your spam/junk folder')
            self.stdout.write('2. Verify EMAIL_HOST_USER and EMAIL_HOST_PASSWORD in .env')
            self.stdout.write('3. Ensure Gmail 2FA and App Password are properly configured')
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'\n❌ Error sending email: {str(e)}')
            )
            self.stdout.write('\nTroubleshooting:')
            self.stdout.write('1. Verify .env file has EMAIL_HOST_USER and EMAIL_HOST_PASSWORD')
            self.stdout.write('2. Check that you\'re using an App Password (not regular Gmail password)')
            self.stdout.write('3. Verify 2-Factor Authentication is enabled on Gmail')
            self.stdout.write('4. Check that SMTP is not blocked by your firewall')
