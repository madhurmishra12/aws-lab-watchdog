
def get_ec2_instances():
    instances = [
        {
            "name": "Practice-Server-1",
            "status": "running",
            "type": "t2.micro"
        },
        {
            "name": "Practice-Server-2",
            "status": "stopped",
            "type": "t2.micro"
        }
    ]

    return instances
