pipeline {
    agent any

    environment {
        TRIVY_CACHE_DIR = '/mnt/containerd-new/trivy-cache'
        TMPDIR = '/mnt/containerd-new/tmp'
    }

    stages {
        stage('Clonage') {
            steps {
                git branch: 'main', credentialsId: 'github-token', url: 'https://github.com/YOUCHI369/mon_projet.git'
            }
        }
        stage('Setup') {
            steps {
                sh '''
                python3 -m venv venv
                venv/bin/pip install --upgrade pip
                venv/bin/pip install -r requirements.txt
                '''
            }
        }
        stage('Tests unitaires') {
            steps {
                sh 'venv/bin/pytest tests/'
            }
        }
        stage('SAST - Bandit') {
            steps {
                sh 'venv/bin/bandit -r src/ -ll'
            }
        }
        stage('Secrets Scan - Gitleaks') {
            steps {
                sh 'gitleaks detect -s . -v'
            }
        }
        stage('Docker Build + Scan') {
            steps {
                sh '''
                docker build -t mon_app:latest .
                trivy image mon_app:latest
                '''
            }
        }
        stage('DAST - OWASP ZAP') {
            steps {
                sh '''
                venv/bin/python src/app.py &
                APP_PID=$!
                sleep 5
                if command -v zap-baseline.py >/dev/null 2>&1; then
                    zap-baseline.py -t http://localhost:5000 || true
                else
                    echo "OWASP ZAP non installe (espace disque limite) - Verification headers HTTP via curl :"
                    curl -i -s http://localhost:5000
                fi
                kill $APP_PID || true
                '''
            }
        }
        stage('Clean') {
            steps {
                sh 'rm -rf venv'
            }
        }
    }

    post {
        success {
            echo "Pipeline DevSecOps réussi"
        }
        failure {
            echo "Pipeline échoué - faille détectée"
        }
    }
}
