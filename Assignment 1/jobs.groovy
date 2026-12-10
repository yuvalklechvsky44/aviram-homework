pipelineJob('build-flask-inventory') {
    definition {
        cpsScm {
            scm {
                git {
                    remote {
                        url('https://github.com/yuvalklechvsky44/aviram-homework.git')
                    }
                    branches('*/main')
                }
            }
            scriptPath('Assignment 1/Jenkinsfile')
        }
    }
}