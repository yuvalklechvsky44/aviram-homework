def repository = 'https://github.com/yuvalklechvsky44/aviram-homework.git'

def pipelines = [
    [job: 'build-flask-inventory', folder: 'Assignment 1', after: null],
    [job: 'build-nginx-proxy', folder: 'Assignment 2', after: 'build-flask-inventory'],
    [job: 'verify-flask-nginx', folder: 'Assignment 3', after: 'build-nginx-proxy']
]

pipelines.each { pipeline ->
    pipelineJob(pipeline.job) {
        if (pipeline.after) {
            properties {
                pipelineTriggers {
                    triggers {
                        upstream {
                            upstreamProjects(pipeline.after)
                        }
                    }
                }
            }
        }

        definition {
            cpsScm {
                scm {
                    git {
                        remote {
                            url(repository)
                        }
                        branches('*/main')
                    }
                }
                scriptPath("${pipeline.folder}/Jenkinsfile")
            }
        }
    }
}