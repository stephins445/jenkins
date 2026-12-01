pipeline {
    // The controller does not need a build agent. Each parallel branch selects one.
    agent none

    options {
        timestamps()
        timeout(time: 10, unit: 'MINUTES')
        // TODO: prevent overlapping runs if your class shares a Jenkins job
    }

    stages {
        stage('Validate on two agents') {
            parallel {
                stage('Agent A') {
                    agent { label 'agent-a' } // TODO: replace with your first agent label
                    steps {
                        checkout scm
                        sh 'python3 -m unittest discover -s tests -v'
                        sh 'printf "Agent A: %s\\n" "$NODE_NAME" > agent-report-a.txt'
                    }
                    post {
                        always {
                            archiveArtifacts artifacts: 'agent-report-a.txt', allowEmptyArchive: true
                        }
                    }
                }

                stage('Agent B') {
                    agent { label 'agent-b' } // TODO: replace with your second agent label
                    steps {
                        checkout scm
                        sh 'python3 -m unittest discover -s tests -v'
                        sh 'printf "Agent B: %s\\n" "$NODE_NAME" > agent-report-b.txt'
                    }
                    post {
                        always {
                            archiveArtifacts artifacts: 'agent-report-b.txt', allowEmptyArchive: true
                        }
                    }
                }
            }
        }
    }
}
