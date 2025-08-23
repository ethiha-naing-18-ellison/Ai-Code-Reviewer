#!/usr/bin/perl
# Perl file with common issues

my $api_key = "sk-1234567890abcdef"; # Hardcoded secret

sub badMethod {
    print "Debug info"; # print in production
    
    # Unused variables
    my $unused_var = "this is never used";
    my $another_unused = "also never used";
    
    # Magic number
    if (length($unused_var) > 1000) {
        print "Large string";
    }
    
    # Global variables
    $GlobalVar = "bad practice";
    
    # Bareword filehandles
    open FILE, "file.txt";
    print FILE "data";
    close FILE;
    
    # Unquoted strings
    use strict;
    require warnings;
    
    # Regex without /o flag
    if ($text =~ /pattern/) {
        print "matched";
    }
}

# Unused function
sub unusedFunction {
    print "Never called";
}
