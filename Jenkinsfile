pipeline {
    agent any

    environment {
        IMAGE_NAME = "simple-gaming-app"
        CONTAINER_NAME = "gaming-app-container"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Python env') {
            steps {
                bat 'python --version'
                bat 'pip install -r requirements.txt'
            }
        }

        stage('Build Docker image') {
            steps {
                bat "docker build -t %IMAGE_NAME% ."
            }
        }

        stage('Run container') {
            steps {
                bat "docker rm -f %CONTAINER_NAME% || exit 0"
                bat "docker run -d --name %CONTAINER_NAME% -p 5001:5000 %IMAGE_NAME%"
                bat 'powershell -Command "Start-Sleep -Seconds 5"'
                bat "docker ps"
                echo "App running at http://localhost:5001"
            }
        }
    }

    post {
        always {
            echo "Pipeline finished (Gaming App)."
        }
    }
}
