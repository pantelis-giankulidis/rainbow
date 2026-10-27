From the repository root, start Solace first and wait until Docker reports it as healthy:

<code>docker compose up -d solace</code> 

<code>docker compose ps solace</code>

Once solace is healthy, start queue provisioning and wait for it to finish:

<code>docker compose up -d solace-init</code>

<code>docker compose ps solace-init</code>

Then start the polisher:

<code>docker compose up -d message-polisher</code>

The Compose file already makes solace-init depend on healthy Solace, and message-polisher depend on solace-init completing successfully. Starting the services in stages can help show where startup is failing. To view the logs:

<code>docker compose logs -f solace solace-init message-polisher</code>

One caveat: Solace’s health check currently checks its HTTP management API, while the polisher connects over SMF messaging. If Solace reports healthy but the connection error persists, the management API may be ready before messaging. Check the Solace logs and wait for its messaging service to finish starting, then retry:

<code>docker compose restart message-polisher</code>