// half-size pictures for phones: node small.js <models folder> <worlds...>
const sh=require(require('os').homedir()+'/Documents/GitHub/prompt-gallery/node_modules/sharp'),[,,d,...ids]=process.argv;
Promise.all(ids.map(i=>sh(`${d}/w${i}.webp`).resize(2048).webp({quality:86}).toFile(`${d}/w${i}s.webp`).then(o=>console.log(i,o.size))));
