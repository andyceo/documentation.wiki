## Pelican

- https://www.fullstackpython.com
- https://blog.getpelican.com/

Showcase: https://github.com/getpelican/pelican/wiki/Powered-by-Pelican


## Jekyll

There is showcase of many Jekyll-powered sites: https://jekyllrb.com/showcase/

Another one: http://planetjekyll.github.io/showcase/


## Hugo

Showcase for Hugo: https://gohugo.io/showcase/

Useful links:

- [Manage Multiple Authors On A Static Blog Created With Hugo](https://www.thepolyglotdeveloper.com/2018/04/manage-multiple-authors-static-blog-created-hugo/)
- [Hugo tips: How to create author pages](https://www.netlify.com/blog/2018/07/24/hugo-tips-how-to-create-author-pages/)

Run server:

    hugo server

And open http://localhost:1313/ in your browser.

You can also use:

    hugo server -F -D --disableFastRender

where:

- `-F`: show items to be published in the future (like blog posts with dates in the future)
- `-D`: show drafts
- `--disableFastRender`: disable lazy-load on page request, generate all content right away

Generate static files to `/tmp/blog-public`, ready to be hosted with Nginx for example:

    hugo --config="/home/user/blog/config.toml" -s /home/user/blog/ -d /tmp/blog-public


### Installation to /usr/local/bin

    export HUGO_RELEASE="0.51"
    sudo wget -P /usr/local/bin https://github.com/gohugoio/hugo/releases/download/v${HUGO_RELEASE}/hugo_${HUGO_RELEASE}_Linux-64bit.tar.gz
    cd /usr/local/bin
    sudo tar xf hugo_${HUGO_RELEASE}_Linux-64bit.tar.gz
    sudo rm hugo_${HUGO_RELEASE}_Linux-64bit.tar.gz

## Hyde

Showacase for Hyde: https://github.com/hyde/hyde#examples
