pipeline {
    agent {
        label 'sp23-bcs-043-linux'
    }

    environment {
        LOCAL_RECEIVER_URL = 'http://host.docker.internal:5001'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Environment Check') {
            steps {
                echo "Job Name: ${env.JOB_NAME}"
                echo "Build Number: ${env.BUILD_NUMBER}"
                echo "Agent Name: ${env.NODE_NAME}"
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v --junitxml=results.xml
                '''
            }
        }
    }

    post {
        always {
            script {
                echo "Stage: Generate Report & Send Report"
                sh '''
                    . venv/bin/activate
                    python send_report.py
                '''
            }
            echo "Stage: Archive Artifacts"
            archiveArtifacts artifacts: 'test-report.json, results.xml', allowEmptyArchive: true
        }
    }
}