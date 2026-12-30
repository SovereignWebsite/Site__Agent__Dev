// Makes the stand-in pictures from the fronts. node front.cjs <folder with *.front.html>  Apache 2.0.
const {chromium}=require("playwright"),fs=require("fs"),path=require("path"),dir=process.argv[2];(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:800}})
for(const f of fs.readdirSync(dir).filter(x=>x.endsWith(".front.html"))){await p.goto("file://"+path.resolve(dir,f));await p.screenshot({path:path.join(__dirname,"..",f.replace(".front.html",".png")),fullPage:true})}await b.close()})()
