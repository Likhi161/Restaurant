# Production Deployment Checklist

## Security Checklist

- [ ] Change `DEBUG = False` in `config.py`
- [ ] Use a strong, randomly generated `SECRET_KEY`
- [ ] Use environment variables for sensitive data:
  - [ ] Database credentials
  - [ ] Secret key
  - [ ] API keys (if any)
- [ ] Enable `SESSION_COOKIE_SECURE = True` (HTTPS only)
- [ ] Set `SESSION_COOKIE_HTTPONLY = True`
- [ ] Set `SESSION_COOKIE_SAMESITE = 'Strict'`
- [ ] Implement CORS if serving API to frontend
- [ ] Add rate limiting to prevent abuse
- [ ] Enable HTTPS/SSL certificates
- [ ] Use environment-specific configurations

## Database Checklist

- [ ] Change MySQL root password
- [ ] Create dedicated database user with limited privileges:
```sql
CREATE USER 'restaurant_app'@'localhost' IDENTIFIED BY 'strong_password';
GRANT SELECT, INSERT, UPDATE, DELETE ON restaurant_db.* TO 'restaurant_app'@'localhost';
FLUSH PRIVILEGES;
```
- [ ] Backup database regularly
- [ ] Enable MySQL binary logging for recovery
- [ ] Set up automated backups
- [ ] Monitor database performance
- [ ] Update MySQL to latest version

## Application Checklist

- [ ] Update all dependencies:
```bash
pip install --upgrade -r requirements.txt
```
- [ ] Remove any test/debug code
- [ ] Test all functionality thoroughly
- [ ] Set up error logging
- [ ] Implement proper exception handling
- [ ] Add monitoring and alerting
- [ ] Set up regular backups for uploads folder
- [ ] Configure file upload limits
- [ ] Clean up old sessions regularly

## Server Checklist

- [ ] Use production WSGI server (Gunicorn/uWSGI, not Flask dev server)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```
- [ ] Use reverse proxy (Nginx/Apache)
- [ ] Configure SSL/TLS certificates (Let's Encrypt)
- [ ] Set up firewall rules
- [ ] Disable unnecessary services
- [ ] Keep OS updated
- [ ] Set up server monitoring
- [ ] Configure log rotation
- [ ] Use separate user account for app

## Nginx Configuration Example

```nginx
server {
    listen 443 ssl http2;
    server_name example.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ {
        alias /path/to/app/static/;
        expires 30d;
    }

    location /uploads/ {
        alias /path/to/app/uploads/;
        expires 7d;
    }
}

server {
    listen 80;
    server_name example.com;
    return 301 https://$server_name$request_uri;
}
```

## Performance Optimization

- [ ] Enable gzip compression
- [ ] Implement caching (Redis/Memcached)
- [ ] Optimize database queries
- [ ] Use CDN for static files
- [ ] Implement image optimization
- [ ] Enable browser caching
- [ ] Minimize CSS/JS files
- [ ] Use connection pooling for database
- [ ] Monitor and optimize slow queries
- [ ] Implement pagination for lists

## Backup Strategy

- [ ] Daily database backups
- [ ] Weekly full system backups
- [ ] Test backup restoration regularly
- [ ] Store backups in separate location
- [ ] Encrypt backups
- [ ] Monitor backup completion

## Monitoring & Logging

- [ ] Set up application logging
- [ ] Monitor server resources (CPU, RAM, Disk)
- [ ] Monitor database performance
- [ ] Set up error tracking (Sentry/Rollbar)
- [ ] Monitor application uptime
- [ ] Set up alerts for critical issues
- [ ] Log all user actions for audit trail
- [ ] Regular log reviews

## Environment Variables Example

Create `.env` file (not in version control):
```
FLASK_ENV=production
DEBUG=False
SECRET_KEY=your-super-secret-random-key-here
DB_HOST=your-db-host
DB_USER=restaurant_app
DB_PASSWORD=strong-password
DB_NAME=restaurant_db
UPLOAD_FOLDER=/var/www/restaurant/uploads
```

## Docker Deployment (Optional)

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV FLASK_ENV=production

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  db:
    image: mysql:5.7
    environment:
      MYSQL_ROOT_PASSWORD: root
      MYSQL_DATABASE: restaurant_db
    volumes:
      - db_data:/var/lib/mysql

  app:
    build: .
    ports:
      - "8000:5000"
    environment:
      - FLASK_ENV=production
      - DB_HOST=db
    depends_on:
      - db

volumes:
  db_data:
```

## Testing Checklist

- [ ] Test all user registration flows
- [ ] Test all login scenarios
- [ ] Test order placement process
- [ ] Test admin menu operations
- [ ] Test file uploads
- [ ] Test error handling
- [ ] Verify 404/500 pages work
- [ ] Test session management
- [ ] Test with different browsers
- [ ] Test on mobile devices
- [ ] Load testing
- [ ] Security testing

## Maintenance Tasks

### Daily
- [ ] Monitor logs
- [ ] Check application health
- [ ] Verify backups completed

### Weekly
- [ ] Review performance metrics
- [ ] Check for updates
- [ ] Clean up old files

### Monthly
- [ ] Security audit
- [ ] Update dependencies
- [ ] Review access logs
- [ ] Database optimization

### Quarterly
- [ ] Full security review
- [ ] Disaster recovery test
- [ ] Capacity planning

## Post-Deployment

1. **Verify Application**
   - Test all routes in production
   - Verify SSL certificate
   - Check database connectivity
   - Test file uploads

2. **Monitor Performance**
   - Check response times
   - Monitor resource usage
   - Review error logs

3. **Document**
   - Document deployment process
   - Create runbooks for common tasks
   - Document disaster recovery procedures

4. **Team Briefing**
   - Brief team on production setup
   - Share access procedures
   - Outline monitoring process

## Rollback Plan

If something goes wrong:
1. Keep previous version available
2. Maintain database backups
3. Have rollback script ready
4. Test rollback procedure regularly
5. Document rollback steps

```bash
# Rollback script example
#!/bin/bash
cd /var/www/restaurant
git checkout previous-version
python app.py --migrate-down
systemctl restart restaurant-app
```

## Contact & Support

- Production support: [contact info]
- Emergency hotline: [phone number]
- On-call schedule: [schedule info]
- Escalation procedures: [process info]

---

**Last Updated**: February 2026
**Version**: 1.0.0
