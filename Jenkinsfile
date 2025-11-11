pipeline {
    agent any

    environment {
        IMAGE_NAME = "simple-gaming-app"
        CONTAINER_NAME = "gaming-app-container"
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Fetching code from GitHub...'
                checkout scm
            }
        }

        stage('Build Python env') {
            steps {
                echo 'Setting up Python environment and installing dependencies...'
                bat 'python --version'
                // Upgrade pip and install requirements safely
                bat 'python -m pip install --upgrade pip'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Build Docker image') {
            steps {
                echo 'Building Docker image...'
                bat "docker build -t %IMAGE_NAME% ."
            }
        }

        stage('Run container') {
            steps {
                echo 'Deploying the Gaming App container...'
                // Remove old container if it exists
                bat "docker rm -f %CONTAINER_NAME% || exit 0"

                // Run container on port 5001
                bat "docker run -d --name %CONTAINER_NAME% -p 5001:5000 %IMAGE_NAME%"

                // Wait a few seconds for app to start
                bat 'powershell -Command "Start-Sleep -Seconds 5"'

                // Verify it's running
                bat "docker ps"

                echo "🎮 Gaming App is now running at http://localhost:5001"
            }
        }
    }

    post {
        success {
            echo "✅ Jenkins pipeline completed successfully! Visit http://localhost:5001"
        }
        failure {
            echo "❌ Build failed. Check logs above."
        }
        always {
            echo "Pipeline finished (Gaming App)."
        }
    }
}
