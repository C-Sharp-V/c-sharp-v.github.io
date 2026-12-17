# c-sharp-v.github.io

The source of https://c-sharp-v.github.io.

The site is the content of the `www` folder: edit the pages directly. To preview it, run `python -m http.server 8080 --directory www` and open http://localhost:8080/.

The `Publish the site` workflow runs on each push, every day and on demand. It sets the package versions in the menu to the latest on nuget.org, then publishes the site. The updated versions are not committed.
