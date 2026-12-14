
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        COMPOSE_PROJECT_NAME = 'freshmart'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/jeffjibson/FreshMart.git'
            }
        }

        stage('Prepare Environment') {
            steps {
                withCredentials([file(credentialsId: 'freshmart-env', variable: 'ENV_FILE')]) {
                    bat 'copy /Y "%ENV_FILE%" .env'
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker compose build web'
            }
        }

        stage('Test Docker Configuration') {
            steps {
                bat 'docker compose config --quiet'
            }
        }

        stage('Deploy FreshMart') {
            steps {
                bat 'docker compose up -d --no-build web'
            }
        }

        stage('Verify Deployment') {
            steps {
                bat 'docker compose ps'
                bat 'curl.exe --fail http://localhost:8000'
            }
        }
    }

    post {
        always {
            script {
                if (fileExists('.env')) {
                    bat 'del /f /q .env'
                }
            }
        }

        success {
            echo 'FreshMart deployment completed successfully!'
        }

        failure {
            echo 'FreshMart pipeline failed. Check the console output.'
        }
    }
}
