FROM amazon/aws-cli:2.17.62

COPY init-aws.sh init-dynamodb.sh /init/

ENTRYPOINT ["/bin/sh", "/init/init-aws.sh"]
