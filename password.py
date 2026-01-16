const fs = require('fs')
const crypto = require('crypto')
var arr = fs.readFileSync('./topPswds.txt', 'utf8').split('\n')
var salted = JSON.parse(fs.readFileSync('./hashedSalted.json', 'utf8'))
const total = Object.keys(salted).length
var cnt = 0
console.time('crack pswds')
l: for (let i = 0; i < arr.length; i++) {
    arr[i] = arr[i].trim()
    for (let usrn in salted) {
        if (salted[usrn] === hashSalt(arr[i], Buffer.from(salted[usrn].slice(0, 128), 'hex'))) {
            console.log(usrn + "'s pswd: " + arr[i])
            delete salted[usrn]
            if (++cnt === total) {
                break l
            }
            break
        }
    }
}
console.timeEnd('crack pswds')
function hashSalt(data, salt = crypto.randomBytes(64)) {
    for (let i = 0; i < 5; i++) {
        data = crypto.createHash('sha256').update(Buffer.concat([salt, Buffer.from(data)])).digest('hex')
    }
    return salt.toString('hex') + data
}







const fs = require('fs')
var arr = fs.readFileSync('./topPswds.txt', 'utf8').split('\n')
var arr2 = fs.readFileSync('./topPswdsHashed.txt', 'utf8').split('\n')
var hashed = JSON.parse(fs.readFileSync('./hashed.json', 'utf8'))
console.time('crack pswds')
for (let usrn in hashed) {
    let i = arr2.indexOf(hashed[usrn])
    if (i !== -1) {
        console.log(usrn + "'s pswd: " + arr[i])
    }
}
console.timeEnd('crack pswds')
