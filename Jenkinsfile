
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'YOUR_GITHUB_REPOSITORY_URL'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m pip install -r requirements.txt'
            }
        }

        stage('Unit Tests') {
            steps {
                sh 'python3 -m pytest -v'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t flask-eks-app:${BUILD_NUMBER} .'
            }
        }
    }
}

