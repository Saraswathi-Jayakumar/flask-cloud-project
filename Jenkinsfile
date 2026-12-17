pipeline {
    agent any

    environment {
        IMAGE_NAME = "saraswathijayakumar/flask-cloud-project:latest"
        EC2_HOST = "13.232.83.254"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $IMAGE_NAME .'
            }
        }

        stage('Docker Hub Login') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DH_USER',
                        passwordVariable: 'DH_PASS'
                    )
                ]) {
                    sh '''
                    echo "$DH_PASS" | docker login \
                    -u "$DH_USER" --password-stdin
                    '''
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                sh 'docker push $IMAGE_NAME'
            }
        }

        stage('Deploy on EC2') {
            steps {
                sshagent(credentials: ['ec2-ssh-key']) {
                    sh '''
                    mkdir -p ~/.ssh
                    ssh-keyscan -H "$EC2_HOST" >> ~/.ssh/known_hosts

                    ssh ubuntu@"$EC2_HOST" \
                    "sudo docker pull $IMAGE_NAME && \
                    (sudo docker rm -f flask-app || true) && \
                    sudo docker run -d \
                    --name flask-app \
                    --restart unless-stopped \
                    -p 5000:5000 $IMAGE_NAME"
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Flask application successfully deployed on AWS EC2!'
        }

        failure {
            echo 'Pipeline failed. Check Jenkins console output.'
        }
    }
}
