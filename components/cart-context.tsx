'use client';
import {createContext,useContext,useEffect,useState} from 'react';
import {products,Product,Variant} from '@/lib/catalog';
export type CartItem={productId:string;variantId:string;quantity:number};
const C=createContext<{items:CartItem[];add:(p:Product,v:Variant,q?:number)=>boolean;update:(id:string,q:number)=>void;ready:boolean}>({items:[],add:()=>false,update:()=>{},ready:false});
export function CartProvider({children}:{children:React.ReactNode}){const[items,setItems]=useState<CartItem[]>([]);const[ready,setReady]=useState(false);
useEffect(()=>{try{const saved=JSON.parse(localStorage.getItem('solstice-cart-v1')||'[]');if(Array.isArray(saved))setItems(saved.filter((i:CartItem)=>{const p=products.find(p=>p.id===i.productId);return p?.variants.some(v=>v.id===i.variantId&&v.available)&&Number.isInteger(i.quantity)&&i.quantity>0}).map((i:CartItem)=>{const v=products.find(p=>p.id===i.productId)!.variants.find(v=>v.id===i.variantId)!;return {...i,quantity:Math.min(i.quantity,v.unlimited?99:v.stock??1)}}));}catch{}setReady(true)},[]);
useEffect(()=>{if(ready)try{localStorage.setItem('solstice-cart-v1',JSON.stringify(items))}catch{}},[items,ready]);
function add(p:Product,v:Variant,q=1){if(!v.available)return false;const current=items.find(i=>i.variantId===v.id)?.quantity||0;const max=v.unlimited?99:v.stock??1;if(current+q>max)return false;setItems(prev=>{const old=prev.find(i=>i.variantId===v.id);return old?prev.map(i=>i.variantId===v.id?{...i,quantity:Math.min(i.quantity+q,max)}:i):[...prev,{productId:p.id,variantId:v.id,quantity:q}]});return true}
function update(id:string,q:number){setItems(prev=>prev.flatMap(i=>{if(i.variantId!==id)return[i];const v=products.find(p=>p.id===i.productId)?.variants.find(v=>v.id===id);if(!v||q<=0)return[];return[{...i,quantity:Math.min(Math.max(1,Math.floor(q)),v.unlimited?99:v.stock??1)}]}))}
return <C.Provider value={{items,add,update,ready}}>{children}</C.Provider>}
export const useCart=()=>useContext(C);
