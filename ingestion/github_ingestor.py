import os
import json
import uuid

from git import Repo

from ingestion.base import BaseIngestor


class GithubIngestor(BaseIngestor):

    def __init__(
        self,
        repo_urls,
        clone_dir="data/repos"
    ):

        self.repo_urls=repo_urls

        self.clone_dir=clone_dir


    def clone_repositories(self):

        os.makedirs(
            self.clone_dir,
            exist_ok=True
        )

        for url in self.repo_urls:

            name=url.split("/")[-1]

            path=os.path.join(
                self.clone_dir,
                name
            )

            if os.path.exists(path):

                print(
                    f"{name} exists"
                )

                continue


            print(
                f"cloning {name}"
            )

            Repo.clone_from(
                url,
                path
            )


    def extract_documents(self):

        documents=[]

        allowed=[

            ".md",

            ".txt",

            ".rst",

            ".py"

        ]


        for repo in os.listdir(
            self.clone_dir
        ):

            repo_path=os.path.join(
                self.clone_dir,
                repo
            )


            for root,dirs,files in os.walk(
                repo_path
            ):

                dirs[:]=[
                    d
                    for d in dirs
                    if d not in [

                        ".git",

                        "node_modules",

                        "venv"

                    ]
                ]


                for file in files:

                    if not any(
                        file.endswith(x)
                        for x in allowed
                    ):

                        continue


                    path=os.path.join(
                        root,
                        file
                    )

                    try:

                        with open(
                            path,
                            "r",
                            encoding="utf-8",
                            errors="ignore"
                        ) as f:

                            text=f.read()


                        if len(text)<300:

                            continue


                        documents.append({

                            "id":
                            str(
                                uuid.uuid4()
                            ),

                            "repo":
                            repo,

                            "path":
                            path,

                            "title":
                            file,

                            "text":
                            text

                        })

                    except:

                        continue


        return documents


    def save_documents(
        self,
        docs
    ):

        os.makedirs(
            "data/raw",
            exist_ok=True
        )

        with open(

            "data/raw/docs.json",

            "w",

            encoding="utf-8"

        ) as f:

            json.dump(

                docs,

                f,

                indent=2

            )



    def ingest(self):

        self.clone_repositories()

        docs=self.extract_documents()

        self.save_documents(
            docs
        )

        print(
            f"saved {len(docs)} docs"
        )