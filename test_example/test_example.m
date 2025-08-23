#import <Foundation/Foundation.h>

@interface MyClass : NSObject
@property (nonatomic, strong) NSString *name;
@end

@implementation MyClass

- (void)helloWorld {
    NSLog(@"Hello, World!");
    
    NSString *unusedVar = @"test";
    int magicNumber = 1000;
    
    NSString *myString = [[NSString alloc] init];
    [myString someMethod];
    
    NSArray *array = [NSArray array];
    [array objectAtIndex:0];
    
    NSString *weakString = @"test";
    [weakString someMethod];
    
    @property (nonatomic, strong) NSString *property;
    
    NSFileManager *fileManager = [NSFileManager defaultManager];
    [fileManager removeItemAtPath:@"file.txt" error:nil];
}

@end
