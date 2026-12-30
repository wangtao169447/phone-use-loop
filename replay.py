"""Offline arithmetic check only. No device access or image recognition."""
import sys
def check(samples):
    for (t,x),(u,y) in zip(samples,samples[1:]):
        if u <= t:
            raise ValueError('Expected increasing timestamps in milliseconds')
        if x*y<0:
            print(u,'ms: crossed target')
        elif abs(y)<abs(x):
            print(u,'ms: moved closer')
        elif x==y:
            print(u,'ms: repeated reading')
        else:
            print(u,'ms: moved farther')
    print('Final absolute gap:',abs(samples[-1][1]),'px. Release outcome requires separate evidence.')
if __name__=='__main__':
    check([tuple(map(int,s.split(','))) for s in sys.argv[1:]] or [(482,27),(762,-8),(1062,2),(1209,2)])
