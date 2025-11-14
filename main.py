import os
import tornado.ioloop
import tornado.web

class PainelHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("pagina_.html")

def make_app():
    return tornado.web.Application([
        (r"/", PainelHandler),
    ],
    template_path=os.path.join(os.path.dirname(__file__), "templates"),
    static_path=os.path.join(os.path.dirname(__file__), "static"),
    debug=False)

if __name__ == "__main__":
    app = make_app()
    app.listen(10000)
    tornado.ioloop.IOLoop.current().start()
