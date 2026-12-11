// GameMaker QOI variant decoder (layout as in UndertaleModTool QoiConverter). in: raw qoi stream file (after "fioq" header) -> out RGBA
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int sx(int v,int bits){int s=32-bits;return (int32_t)((uint32_t)v<<s)>>s;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fseek(f,0,2);long n=ftell(f);rewind(f);uint8_t*d=malloc(n);fread(d,1,n,f);fclose(f);
 int w=d[4]|d[5]<<8,h=d[6]|d[7]<<8; long len=d[8]|d[9]<<8|d[10]<<16|(long)d[11]<<24; uint8_t*p=d+12,*e=p+len;
 uint8_t*o=malloc((long)w*h*4),idx[256]={0}; int r=0,g=0,b=0,a=255,run=0;
 for(long i=0;i<(long)w*h;i++){
  if(run>0)run--; else if(p<e){int b1=*p++;
   if((b1&0xc0)==0x00){int k=(b1&63)<<2;r=idx[k];g=idx[k+1];b=idx[k+2];a=idx[k+3];}
   else if((b1&0xe0)==0x40){run=b1&0x1f;}
   else if((b1&0xe0)==0x60){int b2=*p++;run=(((b1&0x1f)<<8)|b2)+32;}
   else if((b1&0xc0)==0x80){r+=sx((b1>>4)&3,2);g+=sx((b1>>2)&3,2);b+=sx(b1&3,2);}
   else if((b1&0xe0)==0xc0){int m=b1<<8|*p++;r+=sx((m>>8)&31,5);g+=sx((m>>4)&15,4);b+=sx(m&15,4);}
   else if((b1&0xf0)==0xe0){int m=b1<<16|p[0]<<8|p[1];p+=2;r+=sx((m>>15)&31,5);g+=sx((m>>10)&31,5);b+=sx((m>>5)&31,5);a+=sx(m&31,5);}
   else {if(b1&8)r=*p++;if(b1&4)g=*p++;if(b1&2)b=*p++;if(b1&1)a=*p++;}
   r&=255;g&=255;b&=255;a&=255; int k=((r^g^b^a)&63)<<2; idx[k]=r;idx[k+1]=g;idx[k+2]=b;idx[k+3]=a;}
  o[i*4]=r;o[i*4+1]=g;o[i*4+2]=b;o[i*4+3]=a;}
 f=fopen(v[2],"wb");fwrite(o,1,(long)w*h*4,f);fclose(f);printf("%d %d\n",w,h);return 0;}
