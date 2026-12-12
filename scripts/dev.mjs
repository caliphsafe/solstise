import {spawn} from 'node:child_process';
const args=process.argv.slice(2);const value=(flag,fallback)=>{const i=args.indexOf(flag);return i<0?fallback:args[i+1]};
const child=spawn(process.execPath,['node_modules/next/dist/bin/next','dev','--hostname',value('--host','0.0.0.0'),'--port',value('--port','3000')],{stdio:'inherit'});for(const s of ['SIGINT','SIGTERM'])process.on(s,()=>child.kill(s));child.on('exit',code=>process.exit(code??0));
