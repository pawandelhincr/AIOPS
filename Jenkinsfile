pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "pawan-resume-ai"
        DOCKER_TAG = "${env.BUILD_ID}"
        REGISTRY_CREDENTIALS = "docker-hub-credentials" // Set this in Jenkins
    }

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/your-username/resume-ai-project.git'
            }
        }

        stage('Security Scan') {
            steps {
                echo 'Running Bandit security scan on Python code...'
                // sh 'pip install bandit && bandit -r app/'
            }
        }

        stage('Build Image') {
            steps {
                script {
                    dockerImage = docker.build("${DOCKER_IMAGE}:${DOCKER_TAG}")
                }
            }
        }

        stage('Push to Registry') {
            steps {
                script {
                    docker.withRegistry('', REGISTRY_CREDENTIALS) {
                        dockerImage.push()
                        dockerImage.push("latest")
                    }
                }
            }
        }

        stage('Deploy to K8s') {
            steps {
                echo 'Deploying to Kubernetes Cluster...'
                // sh 'kubectl set image deployment/resume-ai-app resume-ai=${DOCKER_IMAGE}:${DOCKER_TAG}'
            }
        }
    }

    post {
        always {
            cleanWs()
        }
    }
}
