import pathlib
H=pathlib.Path(__file__).parent
t=(H/"template.html").read_text(); d=(H/"data.json").read_text(); b=(H/"back-data.json").read_text(); i=(H/"back-i18n.json").read_text()
(H/"plakatovna.html").write_text(t.replace("__DATA__",d).replace("__BACKI18N__",i).replace("__BACK__",b))
print((H/"plakatovna.html").stat().st_size//1024,"KB")
